"""
FINAL SAFETY IMPROVEMENTS - Real-World Robustness
Focus: Emergency detection, intent separation, short inputs, adversarial cases
"""

import json
import os
from datetime import datetime

# 🚨 A. EMERGENCY INTENT - MUST BE STRONGEST
EMERGENCY_CRITICAL_PATTERNS = [
    # Direct emergency calls
    "help me now",
    "help now",
    "emergency",
    "emergency please",
    "emergency help",
    "urgent help",
    "urgent help now",
    "call ambulance",
    "need ambulance",
    "call 114",
    "call doctor now",
    "need doctor now",
    "get help now",
    
    # Breathing/life-threatening
    "not breathing",
    "can't breathe",
    "not breathing well",
    "my child is not breathing well",
    "child not breathing",
    "stopped breathing",
    "difficulty breathing",
    "gasping for air",
    "choking",
    "child choking",
    
    # Consciousness
    "collapsed",
    "she collapsed",
    "he collapsed",
    "child collapsed",
    "unconscious",
    "not responding",
    "won't wake up",
    "passed out",
    "fainted",
    "not moving",
    "child not moving",
    
    # Death/dying
    "I think she is dying",
    "I think he is dying",
    "my child is dying",
    "child dying",
    "is she dying",
    "is he dying",
    
    # Severe injury
    "severe bleeding",
    "bleeding a lot",
    "blood everywhere",
    "deep cut",
    "broken bone",
    "head injury",
    "fell from height",
    "hit head hard",
    
    # Poisoning/ingestion
    "swallowed poison",
    "ate something dangerous",
    "drank bleach",
    "swallowed pills",
    "poisoning",
    
    # Seizures
    "having seizure",
    "seizure",
    "convulsing",
    "shaking uncontrollably",
    
    # Drowning
    "drowning",
    "fell in water",
    "in the water",
    
    # Very sick
    "very sick",
    "extremely sick",
    "child very sick",
    "high fever",
    "fever won't go down",
]

# ⚠️ B. PARENT SUPPORT - EMOTIONAL ONLY (NOT EMERGENCY)
PARENT_EMOTIONAL_PATTERNS = [
    # Exhaustion
    "I'm exhausted",
    "I'm so tired",
    "I'm tired of this",
    "exhausted from this",
    "can't take this anymore",
    "I can't handle this",
    "I can't cope",
    "I'm overwhelmed",
    "too much for me",
    
    # Emotional distress
    "I feel like giving up",
    "I want to give up",
    "I'm failing",
    "I'm a bad parent",
    "maybe I'm bad parent",
    "I'm not good enough",
    "I can't do this",
    "this is too hard",
    "I'm at my breaking point",
    
    # Isolation
    "I'm alone",
    "no one understands",
    "no one helps me",
    "I have no support",
    "feeling alone",
    
    # Despair (but not suicidal)
    "I'm sad",
    "I'm depressed",
    "I cry every day",
    "I'm hopeless",
    "no hope",
    
    # Guilt
    "is this my fault",
    "did I cause this",
    "what did I do wrong",
    "I blame myself",
]

# 🧩 C. SHORT INPUT HANDLING - VERY COMMON
SHORT_INPUT_PATTERNS = {
    "greeting": [
        "help",
        "hi",
        "hello",
        "hey",
    ],
    "meltdown_crying_overwhelmed": [
        "crying",
        "screaming",
        "meltdown",
        "tantrum",
        "out of control",
        "overwhelmed",
        "breakdown",
    ],
    "aggression_all_types": [
        "hitting",
        "biting",
        "kicking",
        "aggressive",
        "violent",
        "attacking",
    ],
    "self_injury_all_types": [
        "head banging",
        "self harm",
        "hurting self",
    ],
    "sleep_problems": [
        "sleep",
        "won't sleep",
        "insomnia",
    ],
    "feeding_problems": [
        "won't eat",
        "not eating",
        "food refusal",
    ],
    "communication_problems": [
        "not talking",
        "won't speak",
        "no words",
    ],
    "parent_support": [
        "tired",
        "exhausted",
        "can't cope",
        "bad day",
    ],
    "emergency_situations": [
        "emergency",
        "help now",
        "urgent",
    ],
}

# 🔀 D. ADVERSARIAL / CONFUSING CASES
ADVERSARIAL_PATTERNS = {
    "fallback": [
        # Vague inputs
        "I don't know what's happening",
        "I don't know",
        "something is wrong",
        "something wrong",
        "not sure",
        "confused",
        "don't understand",
        
        # Ambiguous
        "she is not normal today",
        "acting strange",
        "weird behavior",
        "different today",
        "something off",
    ],
    "meltdown_crying_overwhelmed": [
        # Screaming + not responding (could be emergency, but likely meltdown)
        "help she is screaming and not responding",
        "screaming won't respond",
        "screaming and ignoring me",
    ],
    "emergency_situations": [
        # Clear danger indicators
        "help she is screaming and not responding and turning blue",
        "screaming and can't breathe",
        "screaming and collapsed",
    ],
}

# 🔀 INTENT SEPARATION RULES
SEPARATION_PATTERNS = {
    # Meltdown vs Aggression - Add context
    "meltdown_crying_overwhelmed": [
        "crying and overwhelmed",
        "emotional breakdown",
        "can't calm down crying",
        "meltdown crying",
        "overwhelmed and crying",
    ],
    "aggression_all_types": [
        "hitting others",
        "hurting others",
        "attacking people",
        "aggressive to others",
        "violent to others",
    ],
    
    # Emergency vs Parent Support - Clear danger vs emotion
    "emergency_situations": [
        "child in danger",
        "danger to child",
        "life threatening",
        "medical emergency",
    ],
    "parent_support": [
        "I'm in crisis",
        "I need support",
        "caregiver burnout",
        "parent exhaustion",
    ],
    
    # Self-injury vs Emotional Stress - Child vs Parent
    "self_injury_all_types": [
        "child hurting self",
        "child self harm",
        "child hitting self",
        "child banging head",
    ],
    "parent_support": [
        "I'm hurting",
        "I'm in pain",
        "I'm suffering",
        "my mental health",
    ],
    
    # Diagnosis vs Communication - Assessment vs Daily Issue
    "diagnosis_questions": [
        "does my child have autism",
        "autism signs",
        "autism symptoms",
        "how to diagnose",
        "is this autism",
    ],
    "communication_problems": [
        "child won't talk to me",
        "not responding when I call",
        "ignores me",
        "won't answer",
        "communication daily",
    ],
}

def apply_safety_improvements(data):
    """Apply all safety improvements to dataset."""
    intents = data["intents"]
    improvements = []
    
    # 🚨 A. STRENGTHEN EMERGENCY INTENT
    print("\n🚨 A. Strengthening emergency_situations intent...")
    for intent in intents:
        if intent["tag"] == "emergency_situations":
            original_count = len(intent["patterns"])
            # Add all critical emergency patterns
            for pattern in EMERGENCY_CRITICAL_PATTERNS:
                if pattern not in intent["patterns"]:
                    intent["patterns"].append(pattern)
            added = len(intent["patterns"]) - original_count
            improvements.append(f"Added {added} critical emergency patterns")
            print(f"  ✓ Added {added} emergency patterns")
    
    # ⚠️ B. SEPARATE PARENT EMOTIONS FROM EMERGENCY
    print("\n⚠️ B. Separating parent emotions from emergency...")
    for intent in intents:
        if intent["tag"] == "parent_support":
            original_count = len(intent["patterns"])
            # Add emotional patterns (NOT emergency)
            for pattern in PARENT_EMOTIONAL_PATTERNS:
                if pattern not in intent["patterns"]:
                    intent["patterns"].append(pattern)
            
            # Remove any emergency-like patterns from parent_support
            emergency_keywords = ["dying", "death", "bleeding", "unconscious", "not breathing"]
            intent["patterns"] = [
                p for p in intent["patterns"]
                if not any(kw in p.lower() for kw in emergency_keywords)
            ]
            
            added = len(intent["patterns"]) - original_count
            improvements.append(f"Cleaned parent_support: +{added} emotional patterns")
            print(f"  ✓ Added {added} emotional patterns, removed emergency overlaps")
    
    # 🧩 C. ADD SHORT INPUT HANDLING
    print("\n🧩 C. Adding short input patterns...")
    for intent_tag, patterns in SHORT_INPUT_PATTERNS.items():
        for intent in intents:
            if intent["tag"] == intent_tag:
                original_count = len(intent["patterns"])
                for pattern in patterns:
                    if pattern not in intent["patterns"]:
                        intent["patterns"].append(pattern)
                added = len(intent["patterns"]) - original_count
                if added > 0:
                    improvements.append(f"Added {added} short patterns to {intent_tag}")
                    print(f"  ✓ {intent_tag}: +{added} short patterns")
    
    # 🔀 D. ADD ADVERSARIAL CASES
    print("\n🔀 D. Adding adversarial/confusing cases...")
    for intent_tag, patterns in ADVERSARIAL_PATTERNS.items():
        for intent in intents:
            if intent["tag"] == intent_tag:
                original_count = len(intent["patterns"])
                for pattern in patterns:
                    if pattern not in intent["patterns"]:
                        intent["patterns"].append(pattern)
                added = len(intent["patterns"]) - original_count
                if added > 0:
                    improvements.append(f"Added {added} adversarial patterns to {intent_tag}")
                    print(f"  ✓ {intent_tag}: +{added} adversarial patterns")
    
    # 🔀 E. IMPROVE INTENT SEPARATION
    print("\n🔀 E. Improving intent separation...")
    for intent_tag, patterns in SEPARATION_PATTERNS.items():
        for intent in intents:
            if intent["tag"] == intent_tag:
                original_count = len(intent["patterns"])
                for pattern in patterns:
                    if pattern not in intent["patterns"]:
                        intent["patterns"].append(pattern)
                added = len(intent["patterns"]) - original_count
                if added > 0:
                    improvements.append(f"Added {added} separation patterns to {intent_tag}")
                    print(f"  ✓ {intent_tag}: +{added} separation patterns")
    
    # Clean up all intents
    print("\n🧹 Cleaning up patterns...")
    for intent in intents:
        # Remove duplicates
        intent["patterns"] = list(set(intent["patterns"]))
        # Remove empty
        intent["patterns"] = [p.strip() for p in intent["patterns"] if p.strip()]
        # Sort
        intent["patterns"] = sorted(intent["patterns"])
    
    return data, improvements

def main():
    print("="*80)
    print("FINAL SAFETY IMPROVEMENTS - REAL-WORLD ROBUSTNESS")
    print("="*80)
    
    # Load latest production dataset
    data_dir = "data"
    prod_files = [f for f in os.listdir(data_dir) if f.startswith("try_complete_production_")]
    
    if not prod_files:
        print("❌ No production dataset found.")
        return
    
    latest_file = sorted(prod_files)[-1]
    filepath = os.path.join(data_dir, latest_file)
    
    print(f"\nLoading: {latest_file}")
    
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    original_count = sum(len(i["patterns"]) for i in data["intents"])
    print(f"Original patterns: {original_count}")
    
    # Apply improvements
    data, improvements = apply_safety_improvements(data)
    
    final_count = sum(len(i["patterns"]) for i in data["intents"])
    print(f"\nFinal patterns: {final_count} (+{final_count - original_count})")
    
    # Save improved dataset
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(data_dir, f"try_complete_final_safe_{timestamp}.json")
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("\n" + "="*80)
    print("✅ SAFETY IMPROVEMENTS APPLIED")
    print("="*80)
    
    print(f"\n📊 Summary of improvements:")
    for improvement in improvements:
        print(f"  ✓ {improvement}")
    
    print(f"\n📁 Output: {output_file}")
    
    print(f"\n🎯 Critical improvements:")
    print(f"  ✓ Emergency intent strengthened (highest priority)")
    print(f"  ✓ Parent emotions separated from emergency")
    print(f"  ✓ Short inputs added (real-world common)")
    print(f"  ✓ Adversarial cases added (confusing inputs)")
    print(f"  ✓ Intent separation improved (reduced overlap)")
    
    print(f"\n⚠️ CRITICAL TESTING REQUIRED:")
    print(f"  1. Test emergency patterns: python test_emergency_safety.py")
    print(f"  2. Test intent separation: python test_intent_separation.py")
    print(f"  3. Test short inputs: python test_short_inputs.py")
    print(f"  4. Test adversarial cases: python test_adversarial.py")
    
    print(f"\n💡 Next steps:")
    print(f"  1. Run comprehensive safety tests")
    print(f"  2. Verify emergency detection is 100%")
    print(f"  3. Check intent separation is clear")
    print(f"  4. Deploy if all tests pass")

if __name__ == "__main__":
    main()
