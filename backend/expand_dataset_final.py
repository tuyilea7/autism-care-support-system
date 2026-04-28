"""
FINAL DATASET EXPANSION - Before Training/Fine-Tuning
Expands autism_care.json to include ALL real-world caregiving scenarios
"""

import json
from datetime import datetime
import shutil

print("=" * 80)
print("FINAL DATASET EXPANSION - BEFORE TRAINING")
print("=" * 80)

# Load current dataset
print("\n[1/5] Loading current dataset...")
with open('data/autism_care.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']
print(f"✅ Current intents: {len(intents)}")
print(f"✅ Current patterns: {sum(len(i['patterns']) for i in intents)}")

# Backup current dataset
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_path = f'data/autism_care_backup_{timestamp}.json'
shutil.copy('data/autism_care.json', backup_path)
print(f"✅ Backup created: {backup_path}")

# Helper function to find intent by tag
def find_intent(tag):
    for intent in intents:
        if intent['tag'] == tag:
            return intent
    return None

# Helper function to add patterns to intent
def add_patterns(tag, new_patterns):
    intent = find_intent(tag)
    if intent:
        existing = set(intent['patterns'])
        added = 0
        for pattern in new_patterns:
            if pattern not in existing:
                intent['patterns'].append(pattern)
                added += 1
        return added
    return 0

print("\n[2/5] Expanding dataset coverage...")

# ============================================================================
# 1. SENSORY OVERLOAD (noise, light, textures, crowds)
# ============================================================================
print("\n📊 1. Sensory Overload Coverage...")

sensory_patterns = [
    # Noise sensitivity
    "sensitive to noise",
    "covers ears",
    "scared of loud sounds",
    "can't handle noise",
    "noise bothers him",
    "loud sounds trigger meltdown",
    "screaming at loud noises",
    "afraid of vacuum cleaner",
    "scared of thunder",
    "can't go to noisy places",
    
    # Light sensitivity
    "sensitive to light",
    "squints in bright light",
    "avoids sunlight",
    "bothered by fluorescent lights",
    "covers eyes",
    "light hurts her eyes",
    
    # Texture sensitivity
    "won't wear certain clothes",
    "hates tags in clothes",
    "only wears soft clothes",
    "texture sensitive",
    "won't touch certain textures",
    "refuses to wear shoes",
    "sensory issues with clothing",
    
    # Crowds
    "can't handle crowds",
    "overwhelmed in crowds",
    "meltdown in crowded places",
    "scared of crowds",
    "too many people",
    "sensory overload in public",
]

added = add_patterns("meltdown_crying_overwhelmed", sensory_patterns)
print(f"  ✅ Added {added} sensory overload patterns")

# ============================================================================
# 2. PUBLIC BEHAVIOR CRISES (school, transport, mall)
# ============================================================================
print("\n📊 2. Public Behavior Crises...")

public_crisis_patterns = [
    # School meltdowns
    "meltdown at school",
    "screaming at school",
    "out of control at school",
    "teacher can't handle him",
    "disrupting class",
    "school called me",
    "expelled from school",
    "school says he's too difficult",
    
    # Transport meltdowns
    "meltdown on bus",
    "screaming in car",
    "won't sit in car seat",
    "car ride meltdown",
    "public transport crisis",
    "taxi driver complained",
    
    # Mall/shopping meltdowns
    "meltdown at mall",
    "meltdown in supermarket",
    "screaming in store",
    "tantrum while shopping",
    "can't take her shopping",
    "embarrassed in public",
    "people staring at us",
    "security asked us to leave",
    
    # General public
    "meltdown in public",
    "out of control in public",
    "I can't manage him in public",
    "embarrassing behavior in public",
    "people judging me",
]

added = add_patterns("meltdown_crying_overwhelmed", public_crisis_patterns)
print(f"  ✅ Added {added} public crisis patterns")

# ============================================================================
# 3. SCHOOL REFUSAL & TRANSITION ANXIETY
# ============================================================================
print("\n📊 3. School Refusal & Transition Anxiety...")

school_refusal_patterns = [
    # School refusal
    "won't go to school",
    "refuses school",
    "school refusal",
    "cries before school",
    "hides when it's school time",
    "screams about school",
    "afraid of school",
    "school anxiety",
    "won't get ready for school",
    "fights me every morning",
    
    # Transition anxiety
    "can't handle transitions",
    "meltdown during transitions",
    "change triggers meltdown",
    "routine change problem",
    "won't leave house",
    "won't leave park",
    "transition anxiety",
    "struggles with change",
    "needs same routine",
    "upset when plans change",
]

# Check if school_problems intent exists, if not add to meltdown
school_intent = find_intent("school_problems")
if school_intent:
    added = add_patterns("school_problems", school_refusal_patterns)
else:
    added = add_patterns("meltdown_crying_overwhelmed", school_refusal_patterns)
print(f"  ✅ Added {added} school refusal patterns")

# ============================================================================
# 4. COMMUNICATION REGRESSION (loss of speech)
# ============================================================================
print("\n📊 4. Communication Regression...")

communication_regression_patterns = [
    # Loss of speech
    "stopped talking",
    "he stopped talking",
    "lost speech",
    "used to talk now doesn't",
    "communication regression",
    "not talking anymore",
    "stopped saying words",
    "lost language skills",
    "regression in speech",
    "was talking now silent",
    
    # Reduced communication
    "talking less",
    "fewer words",
    "stopped responding",
    "won't answer anymore",
    "ignores when I call",
    "doesn't respond to name",
    "lost eye contact",
    "stopped looking at me",
]

added = add_patterns("communication_problems", communication_regression_patterns)
print(f"  ✅ Added {added} communication regression patterns")

# ============================================================================
# 5. FEEDING SENSORY REFUSAL
# ============================================================================
print("\n📊 5. Feeding Sensory Refusal...")

feeding_sensory_patterns = [
    # Texture issues
    "won't eat certain textures",
    "gags on food",
    "only eats smooth food",
    "refuses lumpy food",
    "texture sensitive eating",
    "spits out food",
    
    # Limited diet
    "only eats 3 foods",
    "extremely picky eater",
    "won't try new foods",
    "same food every day",
    "limited diet",
    "food refusal",
    
    # Sensory feeding issues
    "sensory feeding problems",
    "won't eat vegetables",
    "only eats white foods",
    "color sensitive eating",
    "smell sensitive eating",
    "won't eat mixed foods",
]

added = add_patterns("feeding_problems", feeding_sensory_patterns)
print(f"  ✅ Added {added} feeding sensory patterns")

# ============================================================================
# 6. SLEEP REGRESSION & NIGHT CRISES
# ============================================================================
print("\n📊 6. Sleep Regression & Night Crises...")

sleep_crisis_patterns = [
    # Sleep regression
    "sleep regression",
    "stopped sleeping through night",
    "used to sleep now doesn't",
    "sleep got worse",
    "waking up more",
    
    # Night crises
    "night terrors",
    "screaming at night",
    "wakes up screaming",
    "night meltdowns",
    "can't calm at night",
    "up all night",
    "no sleep for days",
    "exhausted from no sleep",
    
    # Sleep refusal
    "won't go to bed",
    "fights bedtime",
    "bedtime battle",
    "takes hours to fall asleep",
    "won't stay in bed",
]

added = add_patterns("sleep_problems", sleep_crisis_patterns)
print(f"  ✅ Added {added} sleep crisis patterns")

# ============================================================================
# 7. ADDITIONAL REAL-WORLD PHRASES
# ============================================================================
print("\n📊 7. Additional Real-World Caregiver Phrases...")

# "out of control" - already in meltdown, add variations
out_of_control_patterns = [
    "out of control",
    "I can't control him",
    "I can't manage him",
    "I can't handle him",
    "she's uncontrollable",
    "completely out of control",
    "lost control",
    "no control over behavior",
]
added = add_patterns("meltdown_crying_overwhelmed", out_of_control_patterns)
print(f"  ✅ Added {added} 'out of control' variations")

# "meltdown in public" - already added above
# "he stopped talking" - already added above
# "won't go to school" - already added above

print("\n[3/5] Verifying response structure...")

# Check that all intents have structured responses
structured_count = 0
needs_structure = []

for intent in intents:
    tag = intent['tag']
    responses = intent['responses']
    
    # Skip system intents
    if tag in ['greeting', 'goodbye', 'fallback']:
        continue
    
    # Check if response has structure
    has_structure = False
    for response in responses:
        if any(marker in response for marker in ['Step 1', 'Step 2', 'IMMEDIATE', 'When to', 'What NOT to do']):
            has_structure = True
            break
    
    if has_structure:
        structured_count += 1
    else:
        needs_structure.append(tag)

print(f"✅ Intents with structured responses: {structured_count}/{len(intents)-3}")
if needs_structure:
    print(f"⚠️  Intents needing structure: {', '.join(needs_structure)}")

print("\n[4/5] Saving expanded dataset...")

# Save expanded dataset
with open('data/autism_care.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ Saved to: data/autism_care.json")

# Final statistics
final_pattern_count = sum(len(i['patterns']) for i in intents)
print(f"\n[5/5] Final Statistics:")
print(f"  Total intents: {len(intents)}")
print(f"  Total patterns: {final_pattern_count}")
print(f"  Patterns added: {final_pattern_count - sum(len(i['patterns']) for i in json.load(open(backup_path))['intents'])}")

print("\n" + "=" * 80)
print("DATASET EXPANSION COMPLETE!")
print("=" * 80)

print(f"""
✅ COVERAGE ADDED:
  1. Sensory overload (noise, light, textures, crowds)
  2. Public behavior crises (school, transport, mall)
  3. School refusal and transition anxiety
  4. Communication regression (loss of speech)
  5. Feeding sensory refusal cases
  6. Sleep regression and night crises
  7. Real-world caregiver phrases

📁 FILES:
  Backup: {backup_path}
  Updated: data/autism_care.json

🎯 NEXT STEPS:
  1. Update rule-based keywords in chatbot.py
  2. Test expanded coverage
  3. Verify response structure for all intents
  4. THEN proceed with training/fine-tuning

⚠️  IMPORTANT:
  Some intents may need response structure improvements.
  Review intents: {', '.join(needs_structure) if needs_structure else 'All good!'}
""")

print("=" * 80)
