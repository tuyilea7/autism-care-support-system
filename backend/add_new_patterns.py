"""
Add new simple patterns to existing intents to improve accuracy
"""
import json
import shutil
from datetime import datetime

# Backup original file
backup_file = f'data/try_complete_backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
shutil.copy('data/try_complete.json', backup_file)
print(f"✓ Backup created: {backup_file}")

# Load current dataset
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# New patterns to add to existing intents
new_patterns = {
    "meltdown_handling": [
        "my child is crying",
        "my child is crying nonstop",
        "my kid keeps crying",
        "baby is crying a lot",
        "child is screaming",
        "my child is very upset",
        "my child looks distressed",
        "my kid is not calm",
        "child is shouting loudly",
        "my child is panicking",
        "my child seems overwhelmed"
    ],
    "self_injury_behavior": [
        "my child is hitting himself",
        "my child is hitting his head",
        "child is hurting himself",
        "my kid is biting himself",
        "my child is scratching himself",
        "child is banging head on wall",
        "my child is self harming",
        "my kid keeps hurting himself"
    ],
    "communication_support": [
        "my child is not talking",
        "my child cannot speak",
        "child is not responding",
        "my kid ignores me",
        "my child doesn't answer",
        "my child avoids eye contact",
        "child is not communicating",
        "my child is silent"
    ],
    "feeding_issues": [
        "my child refuses to eat",
        "my kid is not eating",
        "child doesn't want food",
        "my child avoids meals",
        "my kid rejects food",
        "child is picky eater",
        "my child only eats few foods"
    ],
    "sleep_problems": [
        "my child can't sleep",
        "my child wakes up at night",
        "child is not sleeping well",
        "my kid has sleep problems",
        "child refuses to sleep",
        "my child sleeps very late",
        "my child keeps waking up"
    ],
    "aggression_handling": [
        "my child is aggressive",
        "my child hits others",
        "child is fighting",
        "my kid is angry",
        "child is throwing things",
        "my child is violent",
        "my kid is shouting and hitting"
    ]
}

# Add patterns to existing intents
added_count = 0
for intent in data['intents']:
    tag = intent['tag']
    if tag in new_patterns:
        # Get existing patterns
        existing_patterns = set(intent['patterns'])
        
        # Add only new patterns (avoid duplicates)
        for pattern in new_patterns[tag]:
            if pattern not in existing_patterns:
                intent['patterns'].append(pattern)
                added_count += 1
                print(f"  + Added to {tag}: '{pattern}'")

# Save updated dataset
with open('data/try_complete.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Count new totals
total_patterns = sum(len(intent['patterns']) for intent in data['intents'])

print("\n" + "="*70)
print("DATASET UPDATE COMPLETED")
print("="*70)
print(f"Patterns added: {added_count}")
print(f"New total: {len(data['intents'])} intents, {total_patterns} patterns")
print(f"Previous total: 38 intents, 1111 patterns")
print(f"Increase: +{total_patterns - 1111} patterns")
print("="*70)
print("\nNext steps:")
print("1. Test the chatbot with new patterns")
print("2. Re-run fine-tuning with expanded dataset")
print("3. Compare accuracy before/after")
