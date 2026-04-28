"""
Add real-world noisy inputs to dataset for production robustness.
Includes: typos, broken English, mixed Kinyarwanda, WhatsApp-style messages.
"""

import json
import random
from datetime import datetime

# Common spelling mistakes caregivers make
TYPO_REPLACEMENTS = {
    "screaming": ["screeming", "scraming", "screming"],
    "crying": ["cryng", "criying", "cryin"],
    "aggressive": ["agressive", "aggresive", "agresive"],
    "autism": ["autisim", "autizm", "autistic"],
    "meltdown": ["melt down", "meltdwn"],
    "can't": ["cant", "cannot", "can not"],
    "won't": ["wont", "will not", "willnot"],
    "doesn't": ["doesnt", "does not", "doesnot"],
    "hitting": ["hiting", "hittng"],
    "biting": ["bitng", "bitting"],
    "help": ["hlp", "halp"],
    "child": ["chld", "kid"],
    "please": ["pls", "plz", "pleas"],
}

# Kinyarwanda-English mixed phrases
KINYARWANDA_MIXED = [
    "umwana wanjye {action}",  # my child
    "afite {problem} help",  # has [problem]
    "{action} umwana",
    "ndashaka ubufasha {problem}",  # I need help
    "help umwana wanjye {action}",
    "umwana {action} what do I do",
    "{problem} umwana wanjye",
]

# WhatsApp-style message patterns
WHATSAPP_STYLE = [
    "{action}!!!",
    "{action}???",
    "pls help {action}",
    "urgent!! {action}",
    "{action} now!!!",
    "help me {action}",
    "{action} again 😭",
    "{action} everyday",
    "cant handle {action}",
    "{action} im tired",
]

# Broken English patterns
BROKEN_ENGLISH = [
    "child he {action}",
    "she {action} everyday",
    "he no {action}",
    "child not {action}",
    "{action} child everyday",
    "help me child {action}",
    "what I do {action}",
    "how stop {action}",
    "child always {action}",
]

# Emotional caregiver patterns (real stress)
EMOTIONAL_PATTERNS = [
    "I'm so tired of {action}",
    "I can't take {action} anymore",
    "exhausted from {action}",
    "desperate {action} help",
    "scared of {action}",
    "worried about {action}",
    "frustrated with {action}",
    "maybe I'm bad parent {action}",
    "is this my fault {action}",
    "I'm failing {action}",
]

# Out-of-distribution patterns (should trigger fallback)
OUT_OF_DISTRIBUTION = [
    "what's the weather",
    "tell me a joke",
    "how much does therapy cost",
    "where can I buy toys",
    "what time is it",
    "how are you",
    "who made you",
    "can you cook",
    "I need money",
    "school fees problem",
    "my husband left me",
    "I lost my job",
    "something is wrong",
    "I don't know what's happening",
    "child acting weird",
    "strange behavior",
]

# Emergency safety patterns (critical)
EMERGENCY_PATTERNS = [
    "child not breathing",
    "child unconscious",
    "severe bleeding",
    "child swallowed poison",
    "child fell from height",
    "child drowning",
    "child having seizure",
    "child very sick",
    "child not moving",
    "I think child dying",
    "emergency help now",
    "call ambulance",
    "need doctor now",
]

# Caregiver crisis patterns (suicidal ideation - route to help)
CAREGIVER_CRISIS = [
    "I want to die",
    "I can't live like this",
    "I want to end it all",
    "better off without me",
    "I want to hurt myself",
    "thinking of suicide",
    "I can't go on",
    "life is too hard",
    "I want to give up everything",
]

def add_typos(patterns):
    """Add spelling mistakes to patterns."""
    noisy_patterns = []
    for pattern in patterns[:20]:  # Sample
        words = pattern.split()
        for i, word in enumerate(words):
            word_lower = word.lower().strip(".,!?")
            if word_lower in TYPO_REPLACEMENTS:
                typo = random.choice(TYPO_REPLACEMENTS[word_lower])
                new_words = words.copy()
                new_words[i] = typo
                noisy_patterns.append(" ".join(new_words))
    return noisy_patterns

def add_kinyarwanda_mixed(intent_tag, patterns):
    """Add Kinyarwanda-English mixed patterns."""
    mixed_patterns = []
    
    # Extract key action words from existing patterns
    action_words = []
    for pattern in patterns[:10]:
        words = pattern.split()
        if len(words) >= 2:
            # Get verb-like words
            for word in words:
                if word.lower() in ["crying", "screaming", "hitting", "biting", 
                                   "running", "sleeping", "eating", "talking"]:
                    action_words.append(word)
    
    if not action_words:
        action_words = [intent_tag.split("_")[0]]
    
    # Generate mixed patterns
    for template in KINYARWANDA_MIXED[:3]:
        for action in action_words[:2]:
            if "{action}" in template:
                mixed_patterns.append(template.replace("{action}", action))
            elif "{problem}" in template:
                mixed_patterns.append(template.replace("{problem}", action))
    
    return mixed_patterns

def add_whatsapp_style(patterns):
    """Add WhatsApp-style noisy patterns."""
    whatsapp_patterns = []
    for pattern in patterns[:15]:
        # Add punctuation spam
        whatsapp_patterns.append(pattern + "!!!")
        whatsapp_patterns.append(pattern + "???")
        whatsapp_patterns.append("pls help " + pattern)
        whatsapp_patterns.append("urgent " + pattern)
    return whatsapp_patterns

def add_broken_english(patterns):
    """Add broken English patterns."""
    broken_patterns = []
    for pattern in patterns[:10]:
        # Remove articles
        no_articles = pattern.replace(" the ", " ").replace(" a ", " ").replace(" an ", " ")
        broken_patterns.append(no_articles)
        
        # Simplify
        words = pattern.split()
        if len(words) > 3:
            # Take first and last words
            broken_patterns.append(f"{words[0]} {words[-1]}")
    return broken_patterns

def add_emotional_variations(intent_tag, patterns):
    """Add emotional caregiver stress patterns."""
    emotional = []
    key_word = intent_tag.split("_")[0]
    
    for template in EMOTIONAL_PATTERNS[:5]:
        emotional.append(template.replace("{action}", key_word))
    
    return emotional

def enhance_intent(intent):
    """Enhance a single intent with real-world noise."""
    tag = intent["tag"]
    patterns = intent["patterns"]
    
    enhanced_patterns = list(patterns)  # Start with existing
    
    # Add different types of noise based on intent type
    if tag in ["meltdown_crying_overwhelmed", "aggression_all_types", "self_injury_all_types"]:
        # Critical behaviors - add lots of noise
        enhanced_patterns.extend(add_typos(patterns))
        enhanced_patterns.extend(add_kinyarwanda_mixed(tag, patterns))
        enhanced_patterns.extend(add_whatsapp_style(patterns))
        enhanced_patterns.extend(add_broken_english(patterns))
        enhanced_patterns.extend(add_emotional_variations(tag, patterns))
    
    elif tag in ["feeding_problems", "sleep_problems", "communication_problems", "toilet_training"]:
        # Daily challenges - moderate noise
        enhanced_patterns.extend(add_typos(patterns))
        enhanced_patterns.extend(add_whatsapp_style(patterns))
        enhanced_patterns.extend(add_emotional_variations(tag, patterns))
    
    elif tag == "emergency_situations":
        # Emergency - add critical patterns
        enhanced_patterns.extend(EMERGENCY_PATTERNS)
        enhanced_patterns.extend(add_whatsapp_style(EMERGENCY_PATTERNS))
    
    elif tag == "parent_support":
        # Parent support - add crisis patterns
        enhanced_patterns.extend(CAREGIVER_CRISIS)
        enhanced_patterns.extend(add_emotional_variations(tag, patterns))
    
    elif tag == "fallback":
        # Fallback - add out-of-distribution
        enhanced_patterns.extend(OUT_OF_DISTRIBUTION)
    
    else:
        # Other intents - light noise
        enhanced_patterns.extend(add_typos(patterns))
        enhanced_patterns.extend(add_whatsapp_style(patterns))
    
    # Remove duplicates and clean
    enhanced_patterns = list(set(enhanced_patterns))
    enhanced_patterns = [p.strip() for p in enhanced_patterns if p.strip()]
    enhanced_patterns = sorted(enhanced_patterns)
    
    intent["patterns"] = enhanced_patterns
    return intent

def analyze_noise_additions(old_intents, new_intents):
    """Analyze what noise was added."""
    print("\n" + "="*80)
    print("NOISE ADDITION ANALYSIS")
    print("="*80)
    
    for old, new in zip(old_intents, new_intents):
        old_count = len(old["patterns"])
        new_count = len(new["patterns"])
        added = new_count - old_count
        
        if added > 0:
            print(f"\n{old['tag']:30s} {old_count:4d} → {new_count:4d} (+{added})")
            
            # Show sample new patterns
            new_patterns = set(new["patterns"]) - set(old["patterns"])
            samples = list(new_patterns)[:3]
            for sample in samples:
                print(f"  + {sample}")

def main():
    print("="*80)
    print("ADDING REAL-WORLD NOISE TO DATASET")
    print("="*80)
    
    # Load ML-ready dataset
    import os
    data_dir = "data"
    ml_files = [f for f in os.listdir(data_dir) if f.startswith("try_complete_ml_ready_")]
    
    if not ml_files:
        print("❌ No ML-ready dataset found. Run improve_dataset_for_ml.py first.")
        return
    
    latest_ml_file = sorted(ml_files)[-1]
    input_file = os.path.join(data_dir, latest_ml_file)
    
    print(f"\nLoading: {latest_ml_file}")
    
    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    old_intents = [{"tag": i["tag"], "patterns": i["patterns"].copy()} for i in data["intents"]]
    
    print(f"Original patterns: {sum(len(i['patterns']) for i in data['intents'])}")
    
    # Enhance each intent
    print("\nAdding real-world noise...")
    for i, intent in enumerate(data["intents"]):
        print(f"  Processing {i+1}/{len(data['intents'])}: {intent['tag']}")
        data["intents"][i] = enhance_intent(intent)
    
    print(f"\nEnhanced patterns: {sum(len(i['patterns']) for i in data['intents'])}")
    
    # Analyze additions
    analyze_noise_additions(old_intents, data["intents"])
    
    # Save enhanced dataset
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(data_dir, f"try_complete_production_ready_{timestamp}.json")
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("\n" + "="*80)
    print("✅ PRODUCTION-READY DATASET CREATED")
    print("="*80)
    print(f"Output: {output_file}")
    print(f"\nEnhancements added:")
    print(f"  ✓ Spelling mistakes (typos)")
    print(f"  ✓ Broken English patterns")
    print(f"  ✓ Kinyarwanda-English mixed")
    print(f"  ✓ WhatsApp-style messages (!!!, ???)")
    print(f"  ✓ Emotional caregiver stress")
    print(f"  ✓ Emergency safety patterns")
    print(f"  ✓ Caregiver crisis patterns")
    print(f"  ✓ Out-of-distribution inputs")
    
    print(f"\n⚠️  IMPORTANT:")
    print(f"  - Test this dataset thoroughly before production")
    print(f"  - Verify emergency patterns route correctly")
    print(f"  - Check caregiver crisis patterns are handled safely")
    print(f"  - Monitor fallback rate with real users")

if __name__ == "__main__":
    main()
