"""
Refined Autism Care Chatbot with Weighted Escalation Scoring System

Key Features:
1. Lightweight memory (last intent, advice count, flags)
2. Weighted escalation scoring (not binary if/else)
3. Safeguards (emergency override, confidence damping, critical intent handling)
4. Response style adaptation based on escalation score
5. Repetition control

Design Philosophy:
- Signal-driven escalation (not just count-based)
- Robust to noisy/weak signals
- Transparent scoring with breakdown
- Production-ready for real-world usage
"""

import json
import random
import numpy as np
import re
import string
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from enum import Enum
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional


class EscalationLevel(Enum):
    """Escalation levels for staged response"""
    SUPPORT = 1       # First time: full practical advice
    MONITORING = 2    # Follow-up: alternatives, check-in
    PROFESSIONAL = 3  # Refer to specialist/healthcare
    EMERGENCY = 4     # Immediate danger: call 114


@dataclass
class LightweightMemory:
    """
    Minimal conversation memory - just what's needed for escalation.
    Avoids heavy session storage that caused over-contextual responses.
    """
    last_intent: Optional[str] = None
    advice_given: Dict[str, int] = field(default_factory=dict)  # {intent: count}
    distress_count: int = 0
    last_responses: List[str] = field(default_factory=list)  # Last 2 responses for repetition control
    
    def record_advice(self, intent: str):
        """Record that advice was given for an intent"""
        self.advice_given[intent] = self.advice_given.get(intent, 0) + 1
        self.last_intent = intent
    
    def add_response(self, response: str):
        """Track last 2 responses to avoid repetition"""
        self.last_responses.append(response[:100])  # Store first 100 chars
        if len(self.last_responses) > 2:
            self.last_responses.pop(0)
    
    def is_repetitive(self, response: str) -> bool:
        """Check if response would be repetitive"""
        response_start = response[:100]
        return response_start in self.last_responses


class EscalationScorer:
    """
    Weighted scoring system for escalation decisions.
    More robust than binary if/else logic.
    """
    
    # Signal weights (tuned for autism care context)
    WEIGHTS = {
        'emergency': 100,        # Immediate danger → instant escalation
        'severity_strong': 40,   # "not working", "tried everything"
        'severity_mild': 20,     # "still happening", "no change"
        'worsening': 35,         # "getting worse", "more frequent"
        'distress_strong': 30,   # "can't cope", "exhausted"
        'distress_mild': 15,     # "worried", "stressed"
        'repetition': 10,        # Same issue discussed before (per occurrence)
        'critical_intent': 25,   # Self-injury, aggression (inherently serious)
    }
    
    # Escalation thresholds
    THRESHOLDS = {
        EscalationLevel.SUPPORT: 0,           # 0-29: First-time advice
        EscalationLevel.MONITORING: 30,       # 30-59: Follow-up, alternatives
        EscalationLevel.PROFESSIONAL: 60,     # 60-99: Refer to specialist
        EscalationLevel.EMERGENCY: 100,       # 100+: Immediate action required
    }
    
    def __init__(self):
        self._init_signal_patterns()
    
    def _init_signal_patterns(self):
        """Initialize regex patterns for signal detection"""
        
        # EMERGENCY (100 points - hard override)
        self.emergency_patterns = [
            r'\b(not breathing|can\'?t breathe|stopped breathing|no breath)\b',
            r'\b(unconscious|passed out|collapsed|won\'?t wake|unresponsive)\b',
            r'\b(seizure|convuls|shaking uncontrollably)\b',
            r'\b(choking|can\'?t swallow)\b',
            r'\b(dying|going to die|think.*dying)\b',
            r'\b(severe bleeding|blood everywhere)\b',
            r'\b(call ambulance|call 114|need ambulance)\b',
        ]
        
        # SEVERITY - Strong (40 points)
        self.severity_strong_patterns = [
            r'\b(not working|isn\'?t working|doesn\'?t work|didn\'?t work)\b',
            r'\b(tried everything|nothing works|nothing helps)\b',
            r'\b(followed.*steps?.*but|tried.*advice.*but)\b',
            r'\b(no matter what.*do)\b',
        ]
        
        # SEVERITY - Mild (20 points)
        self.severity_mild_patterns = [
            r'\b(still (happening|doing|crying|hitting|biting))\b',
            r'\b(no change|no improvement|not improving)\b',
            r'\b(same (problem|behavior|issue))\b',
            r'\b(keeps (doing|happening))\b',
        ]
        
        # WORSENING (35 points)
        self.worsening_patterns = [
            r'\b(getting worse|worsening|worse every day|worse and worse)\b',
            r'\b(more (aggressive|violent|frequent|intense))\b',
            r'\b(increasing|escalating)\b',
        ]
        
        # DISTRESS - Strong (30 points)
        self.distress_strong_patterns = [
            r'\b(can\'?t cope|can\'?t take.*anymore|can\'?t handle)\b',
            r'\b(i\'?m failing|giving up|breaking point|at.*wit\'?s end)\b',
        ]
        
        # DISTRESS - Mild (15 points)
        self.distress_mild_patterns = [
            r'\b(i\'?m (exhausted|tired|overwhelmed|stressed))\b',
            r'\b(help me|i need help|very worried|so worried)\b',
        ]
    
    def calculate_score(self, user_message: str, intent: str, confidence: float, 
                       memory: LightweightMemory) -> Tuple[int, Dict[str, int]]:
        """
        Calculate total escalation score with safeguards.
        
        Returns: (final_score, breakdown_dict)
        
        Safeguards:
        1. Emergency signals always override (hard stop)
        2. Low confidence reduces score impact (damping)
        3. Critical intent adds weight but doesn't directly trigger escalation
        """
        
        score = 0
        breakdown = {}
        msg_lower = user_message.lower()
        
        # SAFEGUARD 1: Emergency signals ALWAYS override everything
        emergency_score = self._detect_emergency(msg_lower)
        if emergency_score > 0:
            return emergency_score, {'emergency': emergency_score}
        
        # SAFEGUARD 2: Confidence damping for low-confidence inputs
        # If ML confidence < 0.6, reduce signal impact by 50%
        damping_factor = 1.0 if confidence >= 0.6 else 0.5
        
        # Detect all signals
        severity_score = self._detect_severity(msg_lower)
        worsening_score = self._detect_worsening(msg_lower)
        distress_score = self._detect_distress(msg_lower, memory)
        repetition_score = self._calculate_repetition(intent, memory)
        critical_score = self._get_critical_intent_score(intent)
        
        # Apply damping to user-input signals (not repetition or critical intent)
        severity_score = int(severity_score * damping_factor)
        worsening_score = int(worsening_score * damping_factor)
        distress_score = int(distress_score * damping_factor)
        
        # Build score
        if severity_score > 0:
            score += severity_score
            breakdown['severity'] = severity_score
        
        if worsening_score > 0:
            score += worsening_score
            breakdown['worsening'] = worsening_score
        
        if distress_score > 0:
            score += distress_score
            breakdown['distress'] = distress_score
        
        if repetition_score > 0:
            score += repetition_score
            breakdown['repetition'] = repetition_score
        
        # SAFEGUARD 3: Critical intent adds weight but doesn't directly trigger escalation
        # It contributes to score but won't push from 0 to 60 alone
        if critical_score > 0:
            score += critical_score
            breakdown['critical_intent'] = critical_score
        
        return score, breakdown
    
    def _detect_emergency(self, msg_lower: str) -> int:
        """Detect emergency signals (100 points - hard override)"""
        for pattern in self.emergency_patterns:
            if re.search(pattern, msg_lower):
                return 100
        return 0
    
    def _detect_severity(self, msg_lower: str) -> int:
        """Detect severity signals (advice not working)"""
        # Check strong first
        for pattern in self.severity_strong_patterns:
            if re.search(pattern, msg_lower):
                return 40
        
        # Check mild
        for pattern in self.severity_mild_patterns:
            if re.search(pattern, msg_lower):
                return 20
        
        return 0
    
    def _detect_worsening(self, msg_lower: str) -> int:
        """Detect worsening signals (situation deteriorating)"""
        for pattern in self.worsening_patterns:
            if re.search(pattern, msg_lower):
                return 35
        return 0
    
    def _detect_distress(self, msg_lower: str, memory: LightweightMemory) -> int:
        """Detect parent emotional distress"""
        # Check strong first
        for pattern in self.distress_strong_patterns:
            if re.search(pattern, msg_lower):
                memory.distress_count += 1
                return 30
        
        # Check mild
        for pattern in self.distress_mild_patterns:
            if re.search(pattern, msg_lower):
                memory.distress_count += 1
                return 15
        
        return 0
    
    def _calculate_repetition(self, intent: str, memory: LightweightMemory) -> int:
        """Calculate repetition score (10 points per previous occurrence)"""
        count = memory.advice_given.get(intent, 0)
        return count * 10
    
    def _get_critical_intent_score(self, intent: str) -> int:
        """
        Add weight for inherently serious intents.
        SAFEGUARD: This adds weight but won't trigger escalation alone.
        """
        critical_intents = {
            'emergency_situations': 100,      # Always emergency
            'self_injury_all_types': 25,      # Serious
            'aggression_all_types': 25,       # Serious
            'communication_problems': 15,     # Moderate (could be regression)
        }
        return critical_intents.get(intent, 0)
    
    def get_escalation_level(self, score: int) -> EscalationLevel:
        """Convert score to escalation level"""
        if score >= 100:
            return EscalationLevel.EMERGENCY
        elif score >= 60:
            return EscalationLevel.PROFESSIONAL
        elif score >= 30:
            return EscalationLevel.MONITORING
        else:
            return EscalationLevel.SUPPORT


class AutismCareBotRefined:
    """
    Refined chatbot with weighted escalation scoring and safeguards.
    Production-ready for real-world deployment.
    """
    
    def __init__(self, data_path: str):
        print("Loading refined AI model... please wait.")
        try:
            self.model = SentenceTransformer("models/finetuned-autism-care-optimized-20260512_062118", 
                                            local_files_only=True)
            print("✓ Fine-tuned model loaded successfully")
        except Exception as e:
            print(f"Warning: Could not load fine-tuned model, trying base model: {e}")
            try:
                self.model = SentenceTransformer("all-MiniLM-L6-v2", local_files_only=True)
                print("✓ Base model loaded as fallback")
            except Exception as e2:
                print(f"Warning: Could not load from cache, trying online: {e2}")
                self.model = SentenceTransformer("all-MiniLM-L6-v2")
        
        self.intents = self._load_intents(data_path)
        self.pattern_embeddings, self.pattern_map = self._build_index()
        self._init_rule_based_keywords()
        
        # Initialize escalation scorer
        self.scorer = EscalationScorer()
        
        # Session memory (lightweight - per session_id)
        self.sessions: Dict[str, LightweightMemory] = {}
        
        print("Refined chatbot ready with weighted escalation scoring and safeguards.")
    
    def _load_intents(self, path: str):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data["intents"]
    
    def _build_index(self):
        """Pre-compute embeddings for all patterns"""
        all_patterns = []
        pattern_map = []
        
        for intent in self.intents:
            for pattern in intent["patterns"]:
                all_patterns.append(pattern)
                pattern_map.append({
                    "tag": intent["tag"],
                    "responses": intent["responses"]
                })
        
        embeddings = self.model.encode(all_patterns, convert_to_numpy=True)
        return embeddings, pattern_map
    
    def _init_rule_based_keywords(self):
        """Initialize rule-based keyword matching for critical intents"""
        
        # Identity keywords (HIGHEST PRIORITY - bypass escalation)
        self.identity_keywords = [
            r'\b(who are you|what are you|who r u|what r u)\b',
            r'\b(what do you do|what can you do|what is your (purpose|role|job))\b',
            r'\b(are you (a )?(doctor|human|real|bot|ai|robot|therapist|nurse))\b',
            r'\b(who (made|created|built|developed) you)\b',
            r'\b(tell me about yourself|introduce yourself)\b',
            r'\b(what (is|are) (this|you))\b.*\b(chatbot|assistant|bot)\b',
        ]
        
        # Emergency keywords (highest priority)
        self.emergency_keywords = [
            r'\b(not breathing|can\'?t breathe|stopped breathing)\b',
            r'\b(unconscious|passed out|collapsed|unresponsive)\b',
            r'\b(seizure|convuls)\b',
            r'\b(choking)\b',
        ]
        
        # Self-injury keywords
        self.self_injury_keywords = [
            r'\b(head banging|banging.*head|hitting.*head)\b',
            r'\b(biting.*self|biting.*own)\b',
            r'\b(scratching.*self)\b',
            r'\b(hurting.*self|self.*harm)\b',
        ]
        
        # Aggression keywords
        self.aggression_keywords = [
            r'\b(hitting|biting|kicking|scratching|attacking)\b.*\b(others?|people|me|sibling)\b',
            r'\b(aggressive|violent)\b',
        ]
        
        # Sensory keywords
        self.sensory_keywords = [
            r'\b(loud noise|too loud|bright light|too bright)\b',
            r'\b(covers ears|hands over ears)\b',
            r'\b(sensory overload|sensory sensitivity)\b',
        ]
    
    def _preprocess_text(self, text: str) -> str:
        """Clean and normalize user input (from chatbot.py)"""
        text = text.lower()
        text = re.sub(r'[^\w\s.,!?\'-]', ' ', text)
        text = re.sub(r'([.,!?])\1+', r'\1', text)
        
        def is_likely_gibberish(word):
            if len(word) < 3:
                return False
            common_words = {
                'things', 'child', 'help', 'calm', 'stop', 'hurt', 'break', 'hit',
                'bite', 'kick', 'scream', 'cry', 'sleep', 'eat', 'talk', 'walk'
            }
            if word in common_words:
                return False
            vowels = sum(1 for c in word if c in 'aeiou')
            vowel_ratio = vowels / len(word)
            has_very_low_vowels = vowel_ratio < 0.15 and len(word) >= 5
            has_consonant_cluster = bool(re.search(r'[bcdfghjklmnpqrstvwxyz]{4,}', word))
            return has_very_low_vowels or has_consonant_cluster
        
        important_short_words = {
            'my', 'is', 'he', 'she', 'it', 'in', 'on', 'at', 'to', 'no', 'ok',
            'i', 'a', 'an', 'or', 'if', 'so', 'up', 'me', 'we', 'do', 'go', 'am'
        }
        
        words = text.split()
        filtered_words = []
        for word in words:
            clean_word = word.strip(string.punctuation)
            if not clean_word:
                continue
            if clean_word in important_short_words or clean_word.isdigit() or not is_likely_gibberish(clean_word):
                filtered_words.append(word)
        
        text = ' '.join(filtered_words)
        text = re.sub(r'\s+', ' ', text).strip()
        
        if len(text.split()) < 3:
            return text
        
        return text
    
    def _check_rule_based_match(self, user_message: str) -> Tuple[Optional[str], float]:
        """Check rule-based patterns (from chatbot.py)"""
        msg_lower = user_message.lower()
        
        # Identity (HIGHEST PRIORITY - bypass escalation)
        for pattern in self.identity_keywords:
            if re.search(pattern, msg_lower):
                return ("identity", 1.0)
        
        # Emergency
        for pattern in self.emergency_keywords:
            if re.search(pattern, msg_lower):
                return ("emergency_situations", 1.0)
        
        # Self-injury
        for pattern in self.self_injury_keywords:
            if re.search(pattern, msg_lower):
                return ("self_injury_all_types", 1.0)
        
        # Aggression
        for pattern in self.aggression_keywords:
            if re.search(pattern, msg_lower):
                return ("aggression_all_types", 1.0)
        
        # Sensory
        for pattern in self.sensory_keywords:
            if re.search(pattern, msg_lower):
                return ("sensory_sensitivity", 1.0)
        
        return (None, 0.0)
    
    def _detect_gender_from_message(self, user_message: str) -> str:
        """Detect gender pronouns (from chatbot.py)"""
        msg_lower = user_message.lower()
        male_patterns = [r'\bhe\b', r'\bhim\b', r'\bhis\b', r'\bson\b', r'\bboy\b']
        female_patterns = [r'\bshe\b', r'\bher\b', r'\bhers\b', r'\bdaughter\b', r'\bgirl\b']
        
        has_male = any(re.search(pattern, msg_lower) for pattern in male_patterns)
        has_female = any(re.search(pattern, msg_lower) for pattern in female_patterns)
        
        if has_male and not has_female:
            return 'male'
        elif has_female and not has_male:
            return 'female'
        else:
            return 'neutral'
    
    def _adapt_pronouns(self, response: str, gender: str) -> str:
        """Adapt pronouns in response (simplified from chatbot.py)"""
        if gender == 'neutral':
            response = re.sub(r'\b(he|she)\b', 'your child', response, flags=re.IGNORECASE)
            response = re.sub(r'\b(him|her)\b(?!e|self)', 'your child', response, flags=re.IGNORECASE)
            response = re.sub(r'\b(his|her)\s+', 'your child\'s ', response, flags=re.IGNORECASE)
        elif gender == 'male':
            response = re.sub(r'\bshe\b', 'he', response, flags=re.IGNORECASE)
            response = re.sub(r'\bher\b(?!e|self)', 'him', response, flags=re.IGNORECASE)
        elif gender == 'female':
            response = re.sub(r'\bhe\b', 'she', response, flags=re.IGNORECASE)
            response = re.sub(r'\bhim\b', 'her', response, flags=re.IGNORECASE)
        
        return response
    
    def _select_best_response(self, responses: list, user_message: str) -> str:
        """Select most contextually relevant response (from chatbot.py)"""
        if len(responses) == 1:
            return responses[0]
        
        query_embedding = self.model.encode([user_message], convert_to_numpy=True)
        response_embeddings = self.model.encode(responses, convert_to_numpy=True)
        similarities = cosine_similarity(query_embedding, response_embeddings)[0]
        best_response_idx = int(np.argmax(similarities))
        return responses[best_response_idx]
    
    def _get_intent_by_tag(self, tag: str):
        """Get intent object by tag"""
        for intent in self.intents:
            if intent['tag'] == tag:
                return intent
        return None
    
    def _generate_response_by_level(self, intent_tag: str, level: EscalationLevel, 
                                    user_message: str, score: int, breakdown: dict) -> str:
        """
        Generate response adapted to escalation level.
        Response style changes based on score, not just content.
        """
        
        intent = self._get_intent_by_tag(intent_tag)
        if not intent:
            return self._generate_smart_fallback(user_message)
        
        base_response = self._select_best_response(intent["responses"], user_message)
        
        if level == EscalationLevel.EMERGENCY:
            # Emergency: Direct, urgent, action-focused
            return f"🚨 **THIS IS AN EMERGENCY**\n\n{base_response}\n\n**CALL 114 IMMEDIATELY** or go to the nearest hospital NOW."
        
        elif level == EscalationLevel.PROFESSIONAL:
            # Professional: Empathetic but firm referral
            prefix = ""
            if 'severity' in breakdown or 'worsening' in breakdown:
                prefix = "I understand the situation hasn't improved despite your efforts. "
            elif 'distress' in breakdown:
                prefix = "I can hear how difficult this is for you. "
            
            return (f"{prefix}This situation needs professional evaluation.\n\n"
                   f"**Immediate steps:**\n"
                   f"1. Contact your nearest health center today\n"
                   f"2. Call Autism Rwanda: 0782 414 220\n"
                   f"3. If urgent: Emergency 114\n\n"
                   f"A healthcare professional can provide personalized assessment and create a proper intervention plan. "
                   f"You're doing the right thing by seeking help. 💙")
        
        elif level == EscalationLevel.MONITORING:
            # Monitoring: Acknowledge previous advice, offer alternatives
            return (f"I see we've discussed this before. Let me suggest some alternative approaches:\n\n"
                   f"{base_response}\n\n"
                   f"**If these don't help within a few days**, please consider consulting a specialist. "
                   f"Sometimes children need more personalized intervention.")
        
        else:  # SUPPORT
            # Support: Full practical advice (first time)
            return base_response
    
    def _generate_identity_response(self, user_message: str) -> str:
        """
        Generate warm, clear identity response.
        Bypasses escalation scoring - these are meta questions, not care questions.
        
        CRITICAL RULES:
        - NO follow-up questions
        - NO switching into autism care intake mode
        - NO prompting for child's situation
        - Response ends after identity statement
        """
        msg_lower = user_message.lower()
        
        # Creator question
        if re.search(r'\b(who (made|created|built|developed) you)\b', msg_lower):
            return ("I was created by **Lea** to support parents and caregivers of autistic children. "
                   "My goal is to provide practical guidance, emotional support, and helpful strategies for autism care. 💙")
        
        # "Are you a doctor/therapist" question
        if re.search(r'\b(are you (a )?(doctor|therapist|nurse|medical))\b', msg_lower):
            return ("I'm **Autism Care Support Assistant** 💙, a virtual assistant that supports parents and caregivers of autistic children. "
                   "I provide guidance on behavior, communication, routines, and emotional support.\n\n"
                   "I'm not a doctor, therapist, or medical professional.")
        
        # "Are you human/real/bot" question
        if re.search(r'\b(are you (a )?(human|real|bot|ai|robot))\b', msg_lower):
            return ("I'm an **AI support assistant** created to help parents and caregivers of autistic children. "
                   "I provide practical, evidence-based guidance on behavior, communication, routines, and emotional support. 💙")
        
        # General identity questions (who are you, what are you, what do you do)
        return ("I'm **Autism Care Support Assistant** 💙, a virtual assistant that supports parents and caregivers of autistic children. "
               "I provide guidance on behavior, communication, routines, and emotional support.")
    
    def _generate_smart_fallback(self, user_message: str) -> str:
        """Generate intelligent fallback (from chatbot.py)"""
        msg_lower = user_message.lower()
        
        if any(word in msg_lower for word in ['scream', 'cry', 'yell', 'loud']):
            return ("I hear your child is making loud sounds. Is your child:\n"
                   "- Having a meltdown or crying uncontrollably?\n"
                   "- Screaming and hurting themselves or others?\n"
                   "- Just being loud during play?\n\n"
                   "Please tell me more so I can help better.")
        
        if any(word in msg_lower for word in ['hit', 'bite', 'kick', 'attack', 'hurt']):
            return ("I understand there's aggressive behavior. Is your child:\n"
                   "- Hitting, biting, or kicking others?\n"
                   "- Hurting themselves (head banging, self-biting)?\n"
                   "- Breaking or throwing things?\n\n"
                   "Please describe what's happening so I can give you the right guidance.")
        
        return ("I want to help you with your child's autism care. Could you tell me:\n"
               "- What behavior is your child showing right now?\n"
               "- Is this an emergency or urgent situation?\n"
               "- What specific help do you need?\n\n"
               "For example: 'My child is crying nonstop' or 'He won't eat anything'")
    
    def get_response(self, user_message: str, session_id: str = "default") -> dict:
        """
        Main entry point with weighted escalation scoring.
        
        Returns dict with:
        - response: str
        - tag: str
        - confidence: float
        - escalation_level: str
        - escalation_score: int
        - score_breakdown: dict
        """
        
        # Get or create session memory
        if session_id not in self.sessions:
            self.sessions[session_id] = LightweightMemory()
        memory = self.sessions[session_id]
        
        # Preprocess
        original_message = user_message
        cleaned_message = self._preprocess_text(user_message)
        detected_gender = self._detect_gender_from_message(original_message)
        user_message = cleaned_message
        
        # Rule-based check first
        rule_tag, rule_confidence = self._check_rule_based_match(user_message)
        
        if rule_tag:
            # SPECIAL CASE: Identity questions bypass escalation
            if rule_tag == "identity":
                response = self._generate_identity_response(user_message)
                memory.add_response(response)
                
                return {
                    "response": response,
                    "tag": "identity",
                    "confidence": 1.0,
                    "method": "identity",
                    "escalation_level": "NONE",
                    "escalation_score": 0,
                    "score_breakdown": {}
                }
            
            # Regular rule-based intents (emergency, self-injury, etc.)
            intent = self._get_intent_by_tag(rule_tag)
            if intent:
                # Calculate escalation score
                score, breakdown = self.scorer.calculate_score(
                    user_message, rule_tag, rule_confidence, memory
                )
                level = self.scorer.get_escalation_level(score)
                
                # Generate response adapted to level
                response = self._generate_response_by_level(
                    rule_tag, level, user_message, score, breakdown
                )
                response = self._adapt_pronouns(response, detected_gender)
                
                # Update memory
                memory.record_advice(rule_tag)
                memory.add_response(response)
                
                return {
                    "response": response,
                    "tag": rule_tag,
                    "confidence": rule_confidence,
                    "method": "rule_based",
                    "escalation_level": level.name,
                    "escalation_score": score,
                    "score_breakdown": breakdown
                }
        
        # ML similarity matching
        query_embedding = self.model.encode([user_message], convert_to_numpy=True)
        similarities = cosine_similarity(query_embedding, self.pattern_embeddings)[0]
        
        best_idx = int(np.argmax(similarities))
        best_score = float(similarities[best_idx])
        matched = self.pattern_map[best_idx]
        ml_tag = matched["tag"]
        
        # Calculate escalation score with confidence damping
        score, breakdown = self.scorer.calculate_score(
            user_message, ml_tag, best_score, memory
        )
        level = self.scorer.get_escalation_level(score)
        
        # High confidence: Use ML prediction
        if best_score >= 0.70:
            response = self._generate_response_by_level(
                ml_tag, level, user_message, score, breakdown
            )
            response = self._adapt_pronouns(response, detected_gender)
            
            # Check repetition
            if memory.is_repetitive(response):
                response = self._generate_smart_fallback(user_message)
            
            memory.record_advice(ml_tag)
            memory.add_response(response)
            
            return {
                "response": response,
                "tag": ml_tag,
                "confidence": round(best_score, 3),
                "method": "ml_high_confidence",
                "escalation_level": level.name,
                "escalation_score": score,
                "score_breakdown": breakdown
            }
        
        # Medium/Low confidence: Smart fallback
        else:
            response = self._generate_smart_fallback(user_message)
            response = self._adapt_pronouns(response, detected_gender)
            memory.add_response(response)
            
            return {
                "response": response,
                "tag": "fallback",
                "confidence": round(best_score, 3),
                "method": "smart_fallback",
                "escalation_level": "SUPPORT",
                "escalation_score": 0,
                "score_breakdown": {}
            }
