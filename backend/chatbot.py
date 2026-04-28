import json
import random
import numpy as np
import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class AutismCareBot:
    def __init__(self, data_path: str):
        print("Loading AI model... please wait.")
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.intents = self._load_intents(data_path)
        self.pattern_embeddings, self.pattern_map = self._build_index()
        self._init_rule_based_keywords()
        print("Chatbot ready with rule-based safety layer.")

    def _load_intents(self, path: str):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data["intents"]

    def _build_index(self):
        """Pre-compute embeddings for all patterns."""
        all_patterns = []
        pattern_map = []  # maps index -> (intent_tag, responses)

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
        """Initialize rule-based keyword matching for critical intents (HIGHEST PRIORITY)"""
        
        # Priority 1: EMERGENCY (life-threatening)
        self.emergency_keywords = [
            r'\b(not breathing|can\'?t breathe|stopped breathing|no breath)\b',
            r'\b(unconscious|passed out|collapsed|won\'?t wake|unresponsive)\b',
            r'\b(seizure|convuls|shaking uncontrollably)\b',
            r'\b(choking|can\'?t swallow)\b',
            r'\b(dying|going to die|think.*dying)\b',
            r'\b(severe bleeding|blood everywhere)\b',
            r'\b(call ambulance|call 114|need ambulance|emergency help)\b',
            r'\b(swallowed poison|ate poison|drank.*poison)\b',
            r'\b(head injury|hit head hard|fell.*head)\b',
            r'\b(broken bone|bone sticking out)\b',
        ]
        
        # Priority 2: SELF-INJURY (child harming self)
        self.self_injury_keywords = [
            r'\b(head banging|banging.*head|hitting.*head)\b',
            r'\b(biting.*self|biting.*own|biting.*hand|biting.*arm)\b',
            r'\b(scratching.*self|scratching.*own)\b',
            r'\b(pulling.*hair|hair pulling)\b',
            r'\b(hitting.*self|hitting.*own|slapping.*self)\b',
            r'\b(hurting.*self|hurt.*self|self.*harm)\b',
            r'\b(bruises from.*self|self.*hitting)\b',
        ]
        
        # Priority 3: AGGRESSION (hurting others)
        self.aggression_keywords = [
            r'\b(hitting|biting|kicking|scratching|attacking)\b.*\b(others?|people|me|sibling|classmate|teacher)\b',
            r'\b(aggressive|violent|attacking)\b',
            r'\b(throwing things at|spitting at)\b',
            r'\b(hurting.*others|hurt.*people)\b',
            r'\b(breaking things|destroying|smashing)\b',
        ]
        
        # Priority 4: MELTDOWN/CRYING (emotional overwhelm - CHILD behavior only)
        self.meltdown_keywords = [
            r'\b(meltdown|tantrum|breakdown)\b',
            r'\b(screaming|crying).*\b(nonstop|won\'?t stop|all day|hours)\b',
            r'\b(out of control|can\'?t calm|inconsolable)\b',
            r'\b(child.*overwhelmed|he.*overwhelmed|she.*overwhelmed|emotional.*outburst)\b',
            # Real-world caregiver phrases about CHILD
            r'\b(can\'?t control|can\'?t manage|can\'?t handle).*\b(him|her|child)\b',
            r'\b(meltdown in public|public meltdown)\b',
            r'\b(uncontrollable|lost control).*\b(child|he|she|him|her)\b',
        ]
        
        # Priority 5: COMMUNICATION REGRESSION
        self.communication_regression_keywords = [
            r'\b(stopped talking|he stopped talking|she stopped talking)\b',
            r'\b(lost speech|communication regression)\b',
            r'\b(not talking anymore|won\'?t talk anymore)\b',
            r'\b(used to talk.*now|was talking.*now)\b',
        ]
        
        # Priority 6: SCHOOL REFUSAL
        self.school_refusal_keywords = [
            r'\b(won\'?t go to school|refuses school|school refusal)\b',
            r'\b(afraid of school|scared of school|school anxiety)\b',
            r'\b(cries before school|screams about school)\b',
        ]
        
        # Priority 7: CAREGIVER DISTRESS (emotional parent support - HIGH PRIORITY)
        self.caregiver_distress_keywords = [
            # Emotional distress - using flexible apostrophe matching
            r'\b(i\'?m scared|i am scared|i\'?m afraid|im scared|im afraid)\b',
            r'\b(i\'?m worried|i am worried|very worried|im worried)\b',
            r'\b(i\'?m stressed|i am stressed|so stressed|im stressed)\b',
            r'\b(i\'?m overwhelmed|i am overwhelmed|im overwhelmed)\b',
            # Helplessness
            r'\b(i don\'?t know what to do|don\'?t know what to do|i dont know what to do)\b',
            r'\b(i feel unsafe|i am unsafe)\b',
            r'\b(help me|i need help)\b',
            # Exhaustion and burnout
            r'\b(i\'?m exhausted|i\'?m tired|i can\'?t handle|i\'?m failing|im exhausted|im tired|i cant handle|im failing)\b',
            r'\b(i feel like giving up|i\'?m at.*breaking point|im at.*breaking point)\b',
            r'\b(caregiver.*burnout|parent.*support)\b',
            r'\b(i can\'?t cope|can\'?t take.*anymore|i cant cope|cant take.*anymore)\b',
            r'\b(i\'?m at my wit\'?s end|wit\'?s end|im at my wits end)\b',
        ]

    def _check_rule_based_match(self, user_message: str) -> tuple:
        """
        Check if message matches critical rule-based patterns.
        Returns: (matched_intent_tag, confidence) or (None, 0.0)
        
        PRIORITY ORDER (FINAL PRODUCTION):
        0. Out-of-scope (general knowledge questions) - STRICT ENFORCEMENT
           - Autism-related questions: ALLOWED (let ML handle)
           - General knowledge: BLOCKED (polite refusal)
        1. Emergency (life-threatening) - HIGHEST PRIORITY
        1.5. Sensory sensitivity (HARD SEPARATION from meltdown)
           - If sensory trigger words present → sensory_sensitivity
           - Prevents misclassification as meltdown
        2. Self-injury (child harming self)
        3. Aggression (hurting others)
        4. Caregiver distress (emotional parent support) - BEFORE meltdown
        5. Meltdown/crying/screaming (child behavior)
           - ONLY if NO sensory trigger words
        6. Communication regression
        7. School refusal
        8. ML similarity (if no rule match)
        9. Smart fallback
        
        SPECIAL HANDLING:
        - child_acting_unusual: TRIAGE MODE ONLY (asks clarification questions, no advice)
          Response is defined in autism_care.json and already follows triage mode
        """
        msg_lower = user_message.lower()
        
        # Priority 0: OUT-OF-SCOPE (general knowledge questions)
        # Detect "what is X" or "define X" patterns where X is NOT autism-related
        # 
        # CRITICAL RULE: Autism-related questions should NOT be blocked:
        # ✅ "what is autism" → diagnosis_questions (ALLOWED)
        # ✅ "what are signs of autism" → diagnosis_questions (ALLOWED)
        # ✅ "what causes autism" → diagnosis_questions (ALLOWED)
        # ✅ "what is a meltdown" → meltdown_crying_overwhelmed (ALLOWED)
        # ✅ "what is sensory sensitivity" → sensory_sensitivity (ALLOWED)
        # ✅ "what is stimming" → ALLOWED
        # ✅ "what is echolalia" → ALLOWED
        # 
        # ❌ Only block general knowledge questions unrelated to autism caregiving
        
        # First, check if question is autism-related (ALLOW these)
        autism_related_keywords = [
            r'\bautism\b', r'\bautistic\b', r'\bmeltdown\b', r'\bsensory\b',
            r'\bstimming\b', r'\becholalia\b', r'\bnonverbal\b', r'\bsigns of autism\b',
            r'\bsymptoms of autism\b', r'\bcauses of autism\b', r'\bdiagnosis\b',
            r'\bsensitivity\b', r'\boverload\b', r'\btantrum\b', r'\baggression\b',
            r'\bself.?harm\b', r'\bself.?injury\b', r'\bhead.?banging\b',
            r'\bcommunication\b', r'\bspeech delay\b', r'\brepetitive\b',
            r'\broutine\b', r'\btransition\b', r'\bcaregiver\b', r'\bparent support\b'
        ]
        
        # If question contains autism-related keywords, DO NOT block it
        if any(re.search(pattern, msg_lower) for pattern in autism_related_keywords):
            # Let ML handle autism-related questions
            pass
        else:
            # Check for general knowledge patterns (BLOCK these)
            out_of_scope_patterns = [
                # General technology/internet
                r'\bwhat is (a |an |the )?(transport|car|vehicle|computer|phone|internet|wifi|email|facebook|instagram|whatsapp)\b',
                # General definitions (NOT autism-related)
                r'\bwhat is (a |an |the )?(child|person|human|man|woman|boy|girl|baby)\b',
                # Types/kinds of non-autism things
                r'\bwhat (are|is) (the )?(types?|kinds?) of (transport|vehicle|animal|food|plant|disease)\b',
                # Science/academic subjects
                r'\bdefine (transport|photosynthesis|gravity|mathematics|economics|chemistry|physics|biology)\b',
                # Politics/current events
                r'\bwho is (the )?(president|minister|leader|mayor)\b',
                # General explanations
                r'\bexplain (gravity|religion|politics|history|geography|economics)\b',
                # How-to (non-caregiving)
                r'\bhow to (cook|drive|fix|build|make money|get a job|travel|use)\b',
                # Entertainment
                r'\btell me (a joke|about (movies|sports|music|fashion|tourism))\b',
                # General topics
                r'\bwhat is (weather|football|business|agriculture|engineering|tourism)\b',
                # Medical conditions NOT related to autism caregiving
                r'\bwhat is (diabetes|cancer|malaria|hiv|aids|tuberculosis|hypertension|heart disease)\b',
            ]
            
            for pattern in out_of_scope_patterns:
                if re.search(pattern, msg_lower):
                    return ("out_of_scope", 1.0)
        
        # Priority 1: EMERGENCY (HIGHEST - overrides everything)
        for pattern in self.emergency_keywords:
            if re.search(pattern, msg_lower):
                return ("emergency_situations", 1.0)
        
        # Check for "emergency" keyword anywhere
        if 'emergency' in msg_lower:
            return ("emergency_situations", 1.0)
        
        # Priority 1.5: SENSORY SENSITIVITY (HARD SEPARATION from meltdown)
        # If message contains sensory trigger words, route to sensory_sensitivity
        # This MUST come BEFORE meltdown check to prevent misclassification
        sensory_trigger_words = [
            'light', 'bright', 'lights', 'sunlight', 'fluorescent',
            'noise', 'sound', 'sounds', 'loud', 'noisy', 'volume',
            'texture', 'touch', 'touching', 'feel', 'fabric', 'material',
            'tag', 'tags', 'clothing', 'clothes', 'shirt', 'pants',
            'sensory', 'sensitive', 'sensitivity', 'overload',
            'ears', 'covers ears', 'hands over ears',
            'squint', 'squinting', 'eyes hurt',
            'vacuum', 'thunder', 'siren', 'alarm'
        ]
        
        has_sensory_trigger = any(word in msg_lower for word in sensory_trigger_words)
        
        if has_sensory_trigger:
            # Route to sensory_sensitivity ONLY
            return ("sensory_sensitivity", 1.0)
        
        # Priority 2: SELF-INJURY (child harming self)
        # BUT: Exclude if it's parent emotions ("I'm hurting" vs "child hurting self")
        has_self_injury = any(re.search(p, msg_lower) for p in self.self_injury_keywords)
        has_caregiver_distress = any(re.search(p, msg_lower) for p in self.caregiver_distress_keywords)
        
        if has_self_injury and not has_caregiver_distress:
            # Check if it's about child (not parent)
            if any(word in msg_lower for word in ['child', 'he', 'she', 'son', 'daughter', 'kid', 'baby', 'umwana']):
                return ("self_injury_all_types", 1.0)
        
        # Priority 3: AGGRESSION (hurting others)
        for pattern in self.aggression_keywords:
            if re.search(pattern, msg_lower):
                return ("aggression_all_types", 1.0)
        
        # Priority 4: CAREGIVER DISTRESS (emotional parent support)
        # Check this BEFORE meltdown to catch "I'm overwhelmed" as parent emotion
        has_caregiver_distress = any(re.search(p, msg_lower) for p in self.caregiver_distress_keywords)
        
        # Special case: "I'm worried about my child" should go to parent_support
        # But "my child is crying" should NOT
        has_parent_emotion_about_child = re.search(r'\b(i\'?m worried|i am worried|im worried).*\b(about|for).*\b(my child|child|him|her)\b', msg_lower)
        
        if has_parent_emotion_about_child:
            return ("parent_support", 1.0)
        
        # Check for other caregiver distress patterns
        # ONLY if no child behavior is explicitly mentioned
        # Use word boundaries to avoid false matches (e.g., "he" in "help me")
        has_child_behavior = any(re.search(r'\b' + word + r'\b', msg_lower) for word in ['he', 'she', 'son', 'daughter', 'screaming', 'hitting', 'biting', 'crying', 'meltdown'])
        
        if has_caregiver_distress:
            # If it's ONLY about parent emotions (no child behavior mentioned)
            if not has_child_behavior:
                return ("parent_support", 1.0)
            # If child behavior is mentioned, let ML handle it
            # Example: "I'm worried he is not talking" -> should go to communication, not parent_support
        
        # Priority 5: MELTDOWN/CRYING/SCREAMING (child behavior)
        # ONLY route here if NO sensory trigger words are present
        # Sensory-related meltdowns should go to sensory_sensitivity (checked above)
        for pattern in self.meltdown_keywords:
            if re.search(pattern, msg_lower):
                # Double-check: if sensory words present, skip meltdown routing
                # (sensory_sensitivity should have caught it already, but safety check)
                sensory_check_words = ['light', 'bright', 'noise', 'sound', 'texture', 'touch', 'sensory']
                if not any(word in msg_lower for word in sensory_check_words):
                    return ("meltdown_crying_overwhelmed", 1.0)
        
        # Priority 6: COMMUNICATION REGRESSION
        for pattern in self.communication_regression_keywords:
            if re.search(pattern, msg_lower):
                return ("communication_problems", 1.0)
        
        # Priority 7: SCHOOL REFUSAL
        for pattern in self.school_refusal_keywords:
            if re.search(pattern, msg_lower):
                # Check if school_problems intent exists
                if self._get_intent_by_tag('school_problems'):
                    return ("school_problems", 1.0)
                else:
                    return ("meltdown_crying_overwhelmed", 1.0)
        
        # No rule-based match - proceed to ML
        return (None, 0.0)

    def _detect_gender_from_message(self, user_message: str) -> str:
        """Detect gender pronouns from user message. Returns 'male', 'female', or 'neutral'."""
        msg_lower = user_message.lower()
        
        # Check for male pronouns
        male_patterns = [r'\bhe\b', r'\bhim\b', r'\bhis\b', r'\bson\b', r'\bboy\b', r'\bbrother\b']
        female_patterns = [r'\bshe\b', r'\bher\b', r'\bhers\b', r'\bdaughter\b', r'\bgirl\b', r'\bsister\b']
        
        has_male = any(re.search(pattern, msg_lower) for pattern in male_patterns)
        has_female = any(re.search(pattern, msg_lower) for pattern in female_patterns)
        
        if has_male and not has_female:
            return 'male'
        elif has_female and not has_male:
            return 'female'
        else:
            return 'neutral'
    
    def _adapt_pronouns(self, response: str, gender: str) -> str:
        """Adapt pronouns in response to match detected gender with context awareness."""
        if gender == 'neutral':
            # For neutral gender, use "your child" instead of they/them
            # This is more natural and clearer for parents
            
            # Step 1: Convert reflexive pronouns
            # "himself/herself" → "themself" (singular they, more natural with "your child")
            response = re.sub(r'\b(himself|herself)\b', 'themself', response, flags=re.IGNORECASE)
            
            # Step 2: Convert possessive pronouns FIRST (before object pronouns)
            # "his/her X" → "your child's X" (when followed by a noun)
            response = re.sub(r'\b(his|her)\s+([a-zA-Z])', r"your child's \2", response, flags=re.IGNORECASE)
            
            # Step 3: Convert subject pronouns: he/she → your child
            response = re.sub(r'\bhe\b', 'your child', response, flags=re.IGNORECASE)
            response = re.sub(r'\bshe\b', 'your child', response, flags=re.IGNORECASE)
            
            # Step 4: Convert object pronouns: him/her → your child
            # These are standalone (not followed by a noun)
            response = re.sub(r'\bhim\b', 'your child', response, flags=re.IGNORECASE)
            response = re.sub(r'\bher\b(?!e|self)', 'your child', response, flags=re.IGNORECASE)
            
            # Step 5: Clean up incorrect possessives
            # "your child's away" → "your child away" (possessive used as object)
            # "your child's without" → "your child without"
            response = re.sub(r"\byour child's\s+(away|without|down|up|out|in|off|on)\b", r'your child \1', response, flags=re.IGNORECASE)
            
            # "change your child's into" → "change your child into"
            response = re.sub(r"\bchange your child's into\b", 'change your child into', response, flags=re.IGNORECASE)
            response = re.sub(r"\bmove your child's (away|from|to)\b", r'move your child \1', response, flags=re.IGNORECASE)
            response = re.sub(r"\bcalm your child's\b", 'calm your child', response, flags=re.IGNORECASE)
            
            # Step 6: Clean up any repetitions
            response = re.sub(r'\byour child\s+your child\b', 'your child', response, flags=re.IGNORECASE)
            
        elif gender == 'male':
            # Convert to male pronouns (order matters - compound words first)
            response = re.sub(r'\bherself\b', 'himself', response, flags=re.IGNORECASE)
            
            # Subject pronouns: she → he
            response = re.sub(r'\bshe\b', 'he', response, flags=re.IGNORECASE)
            
            # Possessive pronouns: her → his (when followed by noun)
            response = re.sub(r'\bher\s+([a-zA-Z])', r'his \1', response, flags=re.IGNORECASE)
            
            # Object pronouns: her → him (when NOT followed by noun)
            response = re.sub(r'\bher\b(?!\s+[a-zA-Z]|e|self)', 'him', response, flags=re.IGNORECASE)
            
            # Standalone possessive: hers → his
            response = re.sub(r'\bhers\b', 'his', response, flags=re.IGNORECASE)
            
            # Family terms
            response = re.sub(r'\byour daughter\b', 'your son', response, flags=re.IGNORECASE)
            
        elif gender == 'female':
            # Convert to female pronouns (order matters - compound words first)
            response = re.sub(r'\bhimself\b', 'herself', response, flags=re.IGNORECASE)
            
            # Subject pronouns: he → she
            response = re.sub(r'\bhe\b', 'she', response, flags=re.IGNORECASE)
            
            # Possessive pronouns: his → her (when followed by noun)
            response = re.sub(r'\bhis\s+([a-zA-Z])', r'her \1', response, flags=re.IGNORECASE)
            
            # Object pronouns: him → her (when NOT followed by noun)
            response = re.sub(r'\bhim\b(?!\s+[a-zA-Z])', 'her', response, flags=re.IGNORECASE)
            
            # Family terms
            response = re.sub(r'\byour son\b', 'your daughter', response, flags=re.IGNORECASE)
        
        return response
    
    def _select_best_response(self, responses: list, user_message: str) -> str:
        """Select the most contextually relevant response using semantic similarity."""
        
        # If only one response, return it
        if len(responses) == 1:
            return responses[0]
        
        # Encode user message and all responses
        query_embedding = self.model.encode([user_message], convert_to_numpy=True)
        response_embeddings = self.model.encode(responses, convert_to_numpy=True)
        
        # Calculate similarity between query and each response
        similarities = cosine_similarity(query_embedding, response_embeddings)[0]
        
        # Return the most similar response
        best_response_idx = int(np.argmax(similarities))
        return responses[best_response_idx]

    def _get_intent_by_tag(self, tag: str):
        """Get intent object by tag"""
        for intent in self.intents:
            if intent['tag'] == tag:
                return intent
        return None

    def _generate_smart_fallback(self, user_message: str, ml_tag: str, ml_confidence: float) -> str:
        """Generate intelligent fallback based on context"""
        
        msg_lower = user_message.lower()
        
        # If ML found something with medium confidence (0.5-0.7), use it with disclaimer
        if 0.50 <= ml_confidence < 0.70:
            intent = self._get_intent_by_tag(ml_tag)
            if intent:
                response = self._select_best_response(intent["responses"], user_message)
                return f"I think you're asking about {ml_tag.replace('_', ' ')}. Here's what I can suggest:\n\n{response}\n\n(If this isn't what you meant, please tell me more about what's happening.)"
        
        # Detect topic and ask specific question
        if any(word in msg_lower for word in ['scream', 'cry', 'yell', 'loud', 'noise']):
            return "I hear your child is making loud sounds. Is your child:\n- Having a meltdown or crying uncontrollably?\n- Screaming and hurting themselves or others?\n- Just being loud during play?\n\nPlease tell me more so I can help better."
        
        if any(word in msg_lower for word in ['hit', 'bite', 'kick', 'attack', 'hurt', 'aggressive']):
            return "I understand there's aggressive behavior. Is your child:\n- Hitting, biting, or kicking others?\n- Hurting themselves (head banging, self-biting)?\n- Breaking or throwing things?\n\nPlease describe what's happening so I can give you the right guidance."
        
        if any(word in msg_lower for word in ['eat', 'food', 'meal', 'hungry', 'feed']):
            return "I see you're asking about eating. Is your child:\n- Refusing to eat meals?\n- Only eating certain foods?\n- Having mealtime meltdowns?\n\nTell me more about the feeding issue."
        
        if any(word in msg_lower for word in ['sleep', 'night', 'bed', 'wake', 'tired']):
            return "I understand there's a sleep issue. Is your child:\n- Not falling asleep at night?\n- Waking up frequently?\n- Refusing to go to bed?\n\nDescribe the sleep problem so I can help."
        
        if any(word in msg_lower for word in ['talk', 'speak', 'word', 'language', 'communicate']):
            return "I see you're concerned about communication. Is your child:\n- Not talking or speaking?\n- Lost speech they used to have?\n- Not responding when you call them?\n\nTell me more about the communication concern."
        
        # Use fallback intent from dataset if available
        fallback_intent = self._get_intent_by_tag('fallback')
        if fallback_intent:
            return self._select_best_response(fallback_intent["responses"], user_message)
        
        # Final generic fallback
        return "I want to help you with your child's autism care. Could you tell me:\n- What behavior is your child showing right now?\n- Is this an emergency or urgent situation?\n- What specific help do you need?\n\nFor example: 'My child is crying nonstop' or 'He won't eat anything' or 'She is hitting her siblings'"

    def get_response(self, user_message: str) -> dict:
        """
        Match user message to best intent with rule-based safety layer.
        
        Priority order:
        0. Out-of-scope (general knowledge questions)
        1. Rule-based keyword matching (emergency, self-injury, aggression, meltdown)
        2. ML similarity matching (if confidence >= 0.50)
        3. Smart fallback with context-aware questions
        """
        
        # Detect gender from user message for pronoun adaptation
        detected_gender = self._detect_gender_from_message(user_message)
        
        # STEP 1: Check rule-based patterns FIRST (highest priority)
        rule_tag, rule_confidence = self._check_rule_based_match(user_message)
        
        if rule_tag:
            # Rule-based match found - use it immediately
            intent = self._get_intent_by_tag(rule_tag)
            if intent:
                response = self._select_best_response(intent["responses"], user_message)
                # Adapt pronouns to match user's input
                response = self._adapt_pronouns(response, detected_gender)
                return {
                    "response": response,
                    "tag": rule_tag,
                    "confidence": rule_confidence,
                    "method": "rule_based"
                }
        
        # STEP 2: ML similarity matching
        query_embedding = self.model.encode([user_message], convert_to_numpy=True)
        similarities = cosine_similarity(query_embedding, self.pattern_embeddings)[0]

        best_idx = int(np.argmax(similarities))
        best_score = float(similarities[best_idx])
        matched = self.pattern_map[best_idx]
        ml_tag = matched["tag"]
        
        # STEP 3: Confidence-based decision
        
        # High confidence (>= 0.70): Use ML prediction
        if best_score >= 0.70:
            response = self._select_best_response(matched["responses"], user_message)
            # Adapt pronouns to match user's input
            response = self._adapt_pronouns(response, detected_gender)
            return {
                "response": response,
                "tag": ml_tag,
                "confidence": round(best_score, 3),
                "method": "ml_high_confidence"
            }
        
        # Medium confidence (0.50-0.69): Use ML with disclaimer OR smart fallback
        elif best_score >= 0.50:
            # Use smart fallback which will include ML suggestion
            response = self._generate_smart_fallback(user_message, ml_tag, best_score)
            # Adapt pronouns to match user's input
            response = self._adapt_pronouns(response, detected_gender)
            return {
                "response": response,
                "tag": "medium_confidence",
                "confidence": round(best_score, 3),
                "method": "ml_medium_confidence",
                "suggested_intent": ml_tag
            }
        
        # Low confidence (< 0.50): Smart fallback only
        else:
            response = self._generate_smart_fallback(user_message, ml_tag, best_score)
            # Adapt pronouns to match user's input
            response = self._adapt_pronouns(response, detected_gender)
            return {
                "response": response,
                "tag": "low_confidence",
                "confidence": round(best_score, 3),
                "method": "smart_fallback"
            }
