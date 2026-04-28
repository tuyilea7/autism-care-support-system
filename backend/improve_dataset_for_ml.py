"""
Dataset Improvement Script for ML Training
Expands patterns, balances intents, and adds natural caregiver language variations.
"""

import json
import random
from datetime import datetime
from collections import Counter

# Pattern expansion templates for natural caregiver language
PATTERN_TEMPLATES = {
    "urgent": [
        "urgent help {topic}",
        "emergency {topic}",
        "need help now {topic}",
        "please help {topic}",
        "what do I do {topic}",
    ],
    "emotional": [
        "I'm scared {topic}",
        "I'm worried {topic}",
        "I'm exhausted {topic}",
        "I can't handle {topic}",
        "I don't know what to do {topic}",
        "I'm at my wit's end {topic}",
        "I'm desperate {topic}",
    ],
    "short": [
        "{topic}",
        "help {topic}",
        "{topic} help",
        "{topic} problem",
        "{topic} issue",
    ],
    "question": [
        "why {topic}?",
        "how to {topic}?",
        "what causes {topic}?",
        "how can I stop {topic}?",
        "how do I handle {topic}?",
        "what should I do about {topic}?",
    ],
    "present_tense": [
        "child is {topic}",
        "my child is {topic}",
        "she is {topic}",
        "he is {topic}",
        "my son is {topic}",
        "my daughter is {topic}",
    ],
    "continuous": [
        "child keeps {topic}",
        "won't stop {topic}",
        "constantly {topic}",
        "always {topic}",
        "every day {topic}",
    ],
}

# Specific pattern expansions for each intent
INTENT_EXPANSIONS = {
    "meltdown_crying_overwhelmed": {
        "core_phrases": [
            "meltdown", "crying", "screaming", "tantrum", "overwhelmed",
            "out of control", "can't calm down", "emotional outburst",
            "breakdown", "hysterical", "inconsolable"
        ],
        "variations": [
            "my child is having a meltdown",
            "she won't stop crying",
            "he is screaming nonstop",
            "child crying all day",
            "meltdown in public",
            "tantrum at store",
            "crying for hours",
            "can't calm her down",
            "screaming and crying",
            "emotional breakdown",
            "child is inconsolable",
            "meltdown help",
            "stop meltdown",
            "calm crying child",
            "child overwhelmed",
            "too much crying",
            "nonstop screaming",
            "public meltdown",
            "meltdown at school",
            "after school meltdown",
            "bedtime meltdown",
            "morning meltdown",
            "transition meltdown",
            "change triggered meltdown",
            "sensory meltdown",
            "child rolling on floor",
            "hitting head during meltdown",
            "neighbors complaining noise",
            "sibling scared of screaming",
            "exhausted from meltdowns",
            "multiple meltdowns daily",
        ]
    },
    "aggression_all_types": {
        "core_phrases": [
            "hitting", "biting", "kicking", "aggressive", "violent",
            "hurting others", "attacking", "throwing things", "breaking things",
            "destroying", "scratching", "pinching"
        ],
        "variations": [
            "child is hitting",
            "she is biting",
            "he kicks everyone",
            "aggressive behavior",
            "child hurts siblings",
            "hitting other kids",
            "biting classmates",
            "throwing things at people",
            "breaking things when angry",
            "destroying toys",
            "scratching people",
            "pinching hard",
            "pulling hair",
            "spitting at others",
            "head butting",
            "child becoming violent",
            "aggression at school",
            "hurting pets",
            "attacking family",
            "dangerous behavior",
            "fear of child",
            "child out of control",
            "violent outbursts",
            "aggression getting worse",
            "daily aggression",
            "unpredictable attacks",
            "child hurts me",
            "bruises from child",
            "scared of my child",
            "child expelled for aggression",
        ]
    },
    "self_injury_all_types": {
        "core_phrases": [
            "head banging", "self harm", "hurting himself", "hurting herself",
            "biting self", "hitting self", "scratching self", "self injury"
        ],
        "variations": [
            "child banging head",
            "he is hurting himself",
            "she bites her hand",
            "hitting own face",
            "scratching herself",
            "pulling own hair",
            "head banging on wall",
            "self harm behavior",
            "child hurts self",
            "biting hand until bruised",
            "slapping own face",
            "hitting ears",
            "skin picking",
            "scratching until bleeding",
            "dangerous to self",
            "self injury help",
            "stop head banging",
            "prevent self harm",
            "child in danger from self",
            "bruises from self hitting",
            "wounds from scratching",
            "head banging during meltdown",
            "self injury when upset",
            "biting self when frustrated",
            "hitting self repeatedly",
            "need helmet for head banging",
            "padding walls",
            "self injury emergency",
        ]
    },
    "feeding_problems": {
        "core_phrases": [
            "won't eat", "refuses food", "picky eater", "feeding problems",
            "not eating", "food refusal", "mealtime battles"
        ],
        "variations": [
            "child won't eat",
            "refuses all food",
            "extremely picky eater",
            "only eats one thing",
            "won't try new foods",
            "mealtime battles",
            "child losing weight",
            "not eating enough",
            "gags on food",
            "spits out food",
            "food texture issues",
            "sensory food problems",
            "won't sit for meals",
            "throws food",
            "screams at mealtime",
            "feeding difficulties",
            "child underweight",
            "worried about nutrition",
            "eats nothing",
            "food refusal help",
            "picky eating autism",
            "limited diet",
            "same food every day",
            "won't eat vegetables",
            "won't eat meat",
            "only eats snacks",
            "grazing all day",
            "no proper meals",
        ]
    },
    "sleep_problems": {
        "core_phrases": [
            "won't sleep", "sleep problems", "not sleeping", "insomnia",
            "wakes at night", "bedtime battles", "can't sleep"
        ],
        "variations": [
            "child won't sleep",
            "can't get child to sleep",
            "up all night",
            "wakes every hour",
            "bedtime battles",
            "refuses to sleep",
            "sleep problems autism",
            "insomnia child",
            "awake until midnight",
            "wakes up screaming",
            "night terrors",
            "nightmares every night",
            "won't stay in bed",
            "needs parent to sleep",
            "won't sleep alone",
            "exhausted from no sleep",
            "child sleeps 3 hours",
            "no sleep schedule",
            "irregular sleep",
            "pacing at night",
            "playing all night",
            "screen time affecting sleep",
            "bedtime anxiety",
            "scared of dark",
            "scared of bedroom",
            "sleep medication needed",
            "desperate for sleep",
        ]
    },
    "communication_problems": {
        "core_phrases": [
            "not talking", "won't speak", "no words", "speech delay",
            "communication problems", "nonverbal", "lost words", "regression"
        ],
        "variations": [
            "child not talking",
            "won't speak",
            "no words at all",
            "speech delay",
            "stopped talking",
            "lost words",
            "used to talk now doesn't",
            "regression speech",
            "nonverbal child",
            "can't communicate",
            "doesn't respond to name",
            "ignores me",
            "no eye contact",
            "points instead of talking",
            "grunts instead of words",
            "echolalia repeating",
            "repeats everything",
            "scripting from TV",
            "doesn't ask for things",
            "can't express needs",
            "communication help",
            "how to teach talking",
            "speech therapy needed",
            "AAC device needed",
            "picture communication",
            "PECS system",
            "gestures only",
            "no conversation",
            "speaks but doesn't converse",
        ]
    },
    "toilet_training": {
        "core_phrases": [
            "potty training", "toilet training", "not potty trained",
            "accidents", "won't use toilet", "still in diapers"
        ],
        "variations": [
            "potty training help",
            "child not potty trained",
            "still in diapers age 5",
            "won't use toilet",
            "accidents every day",
            "refuses toilet",
            "scared of toilet",
            "won't sit on potty",
            "holds poop",
            "constipation from holding",
            "bedwetting",
            "wets bed nightly",
            "daytime accidents",
            "toilet training regression",
            "was trained now isn't",
            "afraid of flushing",
            "sensory toilet issues",
            "won't wipe self",
            "hygiene problems",
            "toilet training autism",
            "how to start potty training",
            "readiness signs",
            "older child not trained",
            "teen still in diapers",
            "communication toilet needs",
            "visual schedule toilet",
        ]
    },
    "elopement_running": {
        "core_phrases": [
            "running away", "eloping", "bolting", "escaping", "wandering",
            "child missing", "ran off", "safety concern"
        ],
        "variations": [
            "child runs away",
            "keeps running off",
            "bolts from me",
            "ran into street",
            "child escaped",
            "wandering off",
            "can't find child",
            "child missing",
            "ran toward water",
            "ran toward road",
            "no safety awareness",
            "no stranger danger",
            "eloping behavior",
            "running away help",
            "safety emergency",
            "child ran away",
            "disappeared at store",
            "lost child",
            "GPS tracker needed",
            "door locks needed",
            "fence climbing",
            "window escaping",
            "runs from school",
            "bolts in public",
            "chasing child constantly",
            "exhausted from chasing",
            "dangerous running",
            "water danger",
        ]
    },
    "greeting": {
        "core_phrases": [
            "hello", "hi", "hey", "greetings", "good morning", "good afternoon"
        ],
        "variations": [
            "hello",
            "hi",
            "hey",
            "hi there",
            "hello there",
            "good morning",
            "good afternoon",
            "good evening",
            "greetings",
            "hey there",
            "I need help",
            "can you help me",
            "I have a question",
            "need assistance",
            "is anyone there",
            "can someone help",
            "I'm worried",
            "concerned parent here",
            "where do I start",
            "help please",
            "I need advice",
            "I need guidance",
            "can we talk",
            "feeling lost",
            "don't know where to start",
        ]
    },
    "goodbye": {
        "core_phrases": [
            "bye", "goodbye", "thanks", "thank you", "that's all"
        ],
        "variations": [
            "bye",
            "goodbye",
            "thanks",
            "thank you",
            "thanks for help",
            "appreciate it",
            "that's all",
            "that's enough",
            "I'm done",
            "got what I needed",
            "this was helpful",
            "I understand now",
            "I feel better",
            "will try that",
            "I'll do that",
            "see you later",
            "talk later",
            "bye for now",
            "have a good day",
            "I'll come back",
            "will return later",
            "that covers it",
            "no more questions",
        ]
    },
}

def expand_patterns(intent_tag, existing_patterns):
    """Expand patterns for an intent using templates and variations."""
    expanded = set(existing_patterns)  # Start with existing
    
    # Add intent-specific variations if available
    if intent_tag in INTENT_EXPANSIONS:
        expanded.update(INTENT_EXPANSIONS[intent_tag]["variations"])
        
        # Generate template-based variations
        core_phrases = INTENT_EXPANSIONS[intent_tag]["core_phrases"]
        for phrase in core_phrases[:5]:  # Limit to avoid explosion
            for template_type, templates in PATTERN_TEMPLATES.items():
                for template in templates[:3]:  # Limit templates
                    pattern = template.replace("{topic}", phrase)
                    expanded.add(pattern)
    
    # Add emotional variations
    for pattern in list(existing_patterns)[:10]:  # Sample existing patterns
        # Add "help with" variation
        expanded.add(f"help with {pattern}")
        expanded.add(f"need help {pattern}")
        # Add possessive variations
        if "child" not in pattern.lower():
            expanded.add(f"my child {pattern}")
            expanded.add(f"my son {pattern}")
            expanded.add(f"my daughter {pattern}")
    
    return list(expanded)

def balance_dataset(intents, target_min=40, target_max=100):
    """Balance the number of patterns across intents."""
    for intent in intents:
        current_count = len(intent["patterns"])
        
        if current_count < target_min:
            # Expand patterns
            intent["patterns"] = expand_patterns(intent["tag"], intent["patterns"])
            
            # If still not enough, add more variations
            while len(intent["patterns"]) < target_min:
                # Duplicate and modify existing patterns
                base_pattern = random.choice(intent["patterns"][:10])
                variations = [
                    f"{base_pattern} help",
                    f"urgent {base_pattern}",
                    f"what to do {base_pattern}",
                    f"how to handle {base_pattern}",
                    f"child {base_pattern}",
                ]
                intent["patterns"].extend(variations)
                intent["patterns"] = list(set(intent["patterns"]))  # Remove duplicates
        
        elif current_count > target_max:
            # Trim to target_max
            intent["patterns"] = intent["patterns"][:target_max]
        
        # Remove duplicates and sort
        intent["patterns"] = sorted(list(set(intent["patterns"])))
    
    return intents

def add_natural_variations(intents):
    """Add natural caregiver language variations."""
    stress_phrases = [
        "I can't take this anymore",
        "I'm at my breaking point",
        "this is too hard",
        "I need help now",
        "please help me",
        "I don't know what to do",
        "I'm so tired",
        "I'm exhausted",
        "I'm desperate",
        "I'm scared",
    ]
    
    for intent in intents:
        # Add a few stress-based patterns to each intent
        tag_words = intent["tag"].replace("_", " ").split()
        for phrase in stress_phrases[:3]:
            pattern = f"{phrase} {tag_words[0]}"
            if pattern not in intent["patterns"]:
                intent["patterns"].append(pattern)
    
    return intents

def analyze_dataset(intents):
    """Analyze dataset balance and quality."""
    print("\n" + "="*80)
    print("DATASET ANALYSIS")
    print("="*80)
    
    pattern_counts = [(intent["tag"], len(intent["patterns"])) for intent in intents]
    pattern_counts.sort(key=lambda x: x[1])
    
    print(f"\nTotal intents: {len(intents)}")
    print(f"Total patterns: {sum(count for _, count in pattern_counts)}")
    print(f"\nPattern distribution:")
    print(f"  Minimum: {pattern_counts[0][1]} ({pattern_counts[0][0]})")
    print(f"  Maximum: {pattern_counts[-1][1]} ({pattern_counts[-1][0]})")
    print(f"  Average: {sum(count for _, count in pattern_counts) / len(pattern_counts):.1f}")
    
    print(f"\nIntents by pattern count:")
    for tag, count in pattern_counts:
        bar = "█" * (count // 2)
        print(f"  {tag:30s} {count:3d} {bar}")
    
    # Check for potential overlaps
    print(f"\n" + "="*80)
    print("POTENTIAL OVERLAPS TO REVIEW")
    print("="*80)
    overlap_pairs = [
        ("meltdown_crying_overwhelmed", "aggression_all_types"),
        ("aggression_all_types", "self_injury_all_types"),
        ("communication_problems", "diagnosis_questions"),
        ("parent_support", "professional_help"),
    ]
    
    for tag1, tag2 in overlap_pairs:
        intent1 = next((i for i in intents if i["tag"] == tag1), None)
        intent2 = next((i for i in intents if i["tag"] == tag2), None)
        if intent1 and intent2:
            common = set(intent1["patterns"]) & set(intent2["patterns"])
            if common:
                print(f"\n⚠️  {tag1} ↔ {tag2}")
                print(f"   Common patterns: {len(common)}")
                for pattern in list(common)[:3]:
                    print(f"   - {pattern}")

def main():
    print("="*80)
    print("AUTISM CARE DATASET IMPROVEMENT FOR ML TRAINING")
    print("="*80)
    
    # Load current dataset
    input_file = "data/try_complete_clean_45.json"
    print(f"\nLoading dataset from: {input_file}")
    
    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    intents = data["intents"]
    print(f"Loaded {len(intents)} intents")
    
    # Analyze original dataset
    print("\n" + "="*80)
    print("ORIGINAL DATASET")
    analyze_dataset(intents)
    
    # Improve dataset
    print("\n" + "="*80)
    print("IMPROVING DATASET...")
    print("="*80)
    
    print("\n1. Expanding patterns with natural variations...")
    intents = add_natural_variations(intents)
    
    print("2. Balancing pattern counts across intents...")
    intents = balance_dataset(intents, target_min=50, target_max=100)
    
    print("3. Removing duplicates and cleaning...")
    for intent in intents:
        # Remove duplicates
        intent["patterns"] = list(set(intent["patterns"]))
        # Remove empty patterns
        intent["patterns"] = [p for p in intent["patterns"] if p.strip()]
        # Sort for consistency
        intent["patterns"] = sorted(intent["patterns"])
    
    # Analyze improved dataset
    print("\n" + "="*80)
    print("IMPROVED DATASET")
    analyze_dataset(intents)
    
    # Save improved dataset
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"data/try_complete_ml_ready_{timestamp}.json"
    
    data["intents"] = intents
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"\n" + "="*80)
    print(f"✅ IMPROVED DATASET SAVED")
    print(f"="*80)
    print(f"Output file: {output_file}")
    print(f"\nNext steps:")
    print(f"1. Review the improved dataset")
    print(f"2. Test with your chatbot")
    print(f"3. Measure accuracy improvement")
    print(f"4. If satisfied, replace try_complete_clean_45.json")

if __name__ == "__main__":
    main()
