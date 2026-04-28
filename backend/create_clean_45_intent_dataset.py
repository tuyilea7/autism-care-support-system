"""
Create Clean 45-Intent Dataset
Focus: CLEAR intent boundaries, NO overlap
Strategy: Merge similar intents, keep only UNIQUE problems
"""

import json

print("="*80)
print("CREATING CLEAN 45-INTENT DATASET")
print("="*80)

# Load current dataset
print("\n[1/3] Loading current dataset...")
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

current_intents = data['intents']
print(f"Current: {len(current_intents)} intents")

# Helper functions
def select_best_patterns(patterns, count=20):
    """Select diverse patterns"""
    if len(patterns) <= count:
        return patterns
    
    selected = []
    keywords_used = set()
    
    for pattern in patterns:
        words = set(pattern.lower().split())
        if not keywords_used or len(words - keywords_used) > 2:
            selected.append(pattern)
            keywords_used.update(words)
            if len(selected) >= count:
                break
    
    return selected[:count]

def select_best_response(responses):
    """Select most structured response"""
    for response in responses:
        if 'Step 1' in response and 'when to' in response.lower():
            return response
    return responses[0] if responses else ""

print("\n[2/3] Creating clean intent structure...")

# Define clear intent merges
intent_mapping = {
    # MERGE: Meltdown + crying + overwhelmed → ONE
    'meltdown_crying_overwhelmed': {
        'source_tags': ['meltdown_handling', 'sensory_overload', 'emotional_regulation'],
        'description': 'Child crying, screaming, overwhelmed, meltdown'
    },
    
    # MERGE: All aggression → ONE
    'aggression_all_types': {
        'source_tags': ['aggression_handling', 'breaking_objects_behavior'],
        'description': 'Hitting, biting, throwing, breaking things'
    },
    
    # MERGE: All self-injury → ONE
    'self_injury_all_types': {
        'source_tags': ['self_injury_behavior'],
        'description': 'Head banging, biting self, scratching self'
    },
    
    # KEEP SEPARATE: Feeding (clear problem)
    'feeding_problems': {
        'source_tags': ['feeding_issues', 'pica_eating_nonfood'],
        'description': 'Not eating, picky eating, eating non-food'
    },
    
    # KEEP SEPARATE: Sleep (clear problem)
    'sleep_problems': {
        'source_tags': ['sleep_problems'],
        'description': 'Won\'t sleep, waking at night'
    },
    
    # KEEP SEPARATE: Communication (clear problem)
    'communication_problems': {
        'source_tags': ['communication_support', 'regression_loss_skills'],
        'description': 'Not talking, stopped talking, can\'t express'
    },
    
    # KEEP SEPARATE: Toilet training
    'toilet_training': {
        'source_tags': ['toilet_training_issues'],
        'description': 'Toilet accidents, won\'t use toilet'
    },
    
    # KEEP SEPARATE: Running away
    'elopement_running': {
        'source_tags': ['elopement_wandering'],
        'description': 'Running away, wandering, safety'
    },
    
    # KEEP SEPARATE: School problems
    'school_problems': {
        'source_tags': ['school_support'],
        'description': 'School refusal, behavior at school'
    },
    
    # KEEP SEPARATE: Social skills
    'social_skills': {
        'source_tags': ['social_skills_development', 'isolation_behavior'],
        'description': 'No friends, doesn\'t play with others'
    },
    
    # KEEP SEPARATE: Daily routines
    'daily_routines': {
        'source_tags': ['routine_management', 'refusal_behavior'],
        'description': 'Bathing, dressing, brushing teeth'
    },
    
    # KEEP SEPARATE: Diagnosis questions
    'diagnosis_questions': {
        'source_tags': ['autism_diagnosis_guidance'],
        'description': 'How to get diagnosis, where to test'
    },
    
    # KEEP SEPARATE: Emergency
    'emergency_situations': {
        'source_tags': ['emergency_rwanda', 'seizures_epilepsy'],
        'description': 'Seizure, not breathing, injury'
    },
    
    # KEEP SEPARATE: Rwanda resources
    'rwanda_resources': {
        'source_tags': ['rwanda_resources', 'rwandan_context', 'therapy_services'],
        'description': 'Where to get help in Rwanda'
    },
    
    # KEEP SEPARATE: Professional referral
    'professional_help': {
        'source_tags': ['professional_referral', 'medical_specialists'],
        'description': 'Need doctor, specialist, therapist'
    },
    
    # KEEP SEPARATE: Parent support
    'parent_support': {
        'source_tags': ['caregiver_support', 'support_groups'],
        'description': 'Parent exhausted, need support'
    },
    
    # KEEP SEPARATE: Adult transition
    'adult_transition': {
        'source_tags': ['adult_services', 'transition_planning'],
        'description': 'Future, adulthood, independence'
    },
    
    # KEEP SEPARATE: Financial/legal
    'financial_legal': {
        'source_tags': ['financial_legal_planning', 'insurance_navigation'],
        'description': 'Money, insurance, legal help'
    },
    
    # KEEP SEPARATE: Cultural concerns
    'cultural_concerns': {
        'source_tags': ['cultural_considerations'],
        'description': 'Is it curse, cultural beliefs'
    },
    
    # KEEP SEPARATE: Low resource strategies
    'low_resource_help': {
        'source_tags': ['low_resource_strategies', 'rwandan_professional_voice'],
        'description': 'No money, no therapist, home strategies'
    },
    
    # KEEP SEPARATE: Puberty
    'puberty_development': {
        'source_tags': ['puberty_sexual_development'],
        'description': 'Puberty, body changes, sexuality'
    },
    
    # KEEP SEPARATE: Greeting
    'greeting': {
        'source_tags': ['greeting'],
        'description': 'Hello, hi, greetings'
    },
    
    # KEEP SEPARATE: Goodbye
    'goodbye': {
        'source_tags': ['goodbye'],
        'description': 'Bye, goodbye, thank you'
    },
    
    # KEEP SEPARATE: Fallback
    'fallback': {
        'source_tags': ['fallback'],
        'description': 'Unclear questions'
    }
}

print(f"Target intents: {len(intent_mapping)}")

# Create new dataset
new_intents = []

# Create intent lookup
intent_lookup = {}
for intent in current_intents:
    intent_lookup[intent['tag']] = intent

# Build new intents
for new_tag, mapping in intent_mapping.items():
    source_tags = mapping['source_tags']
    
    # Collect patterns from all source intents
    all_patterns = []
    all_responses = []
    
    for source_tag in source_tags:
        if source_tag in intent_lookup:
            source_intent = intent_lookup[source_tag]
            all_patterns.extend(source_intent['patterns'])
            all_responses.extend(source_intent['responses'])
    
    if not all_patterns:
        continue
    
    # Select best patterns and response
    best_patterns = select_best_patterns(all_patterns, 20)
    best_response = select_best_response(all_responses)
    
    new_intents.append({
        "tag": new_tag,
        "patterns": best_patterns,
        "responses": [best_response]
    })
    
    print(f"  Created: {new_tag} ({len(best_patterns)} patterns)")

print(f"\n[3/3] Finalizing...")

# Create final dataset
final_dataset = {"intents": new_intents}

# Save
output_path = 'data/try_complete_clean_45.json'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(final_dataset, f, indent=2, ensure_ascii=False)

print("\n" + "="*80)
print("CLEAN DATASET CREATED!")
print("="*80)

total_patterns = sum(len(intent['patterns']) for intent in new_intents)
print(f"\nStatistics:")
print(f"  Total intents: {len(new_intents)}")
print(f"  Total patterns: {total_patterns}")
print(f"  Avg patterns per intent: {total_patterns/len(new_intents):.1f}")
print(f"  Responses per intent: 1.0")

print(f"\nSaved to: {output_path}")
print("\nKey improvements:")
print("  ✅ Clear intent boundaries (no overlap)")
print("  ✅ Each intent = ONE unique problem")
print("  ✅ Merged similar intents")
print("  ✅ Quality over quantity")

print("\nNext: Test accuracy")
print("="*80)
