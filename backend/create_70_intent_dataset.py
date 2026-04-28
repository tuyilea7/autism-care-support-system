"""
Create a 70-Intent Medium-Scale Dataset

Strategy:
1. Keep good existing intents (20-25)
2. Split broad intents into specific ones (38 → 70)
3. Each intent: 15-25 patterns, ONE response
4. Maintain Rwanda context
5. Ensure accuracy 85%+ with gap <5%
"""

import json
from datetime import datetime

print("="*80)
print("CREATING 70-INTENT MEDIUM-SCALE DATASET")
print("="*80)

# Load current dataset
print("\n[1/3] Loading current dataset...")
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

current_intents = data['intents']
print(f"Current intents: {len(current_intents)}")

# Define how to split broad intents
print("\n[2/3] Planning intent splits...")

intent_splits = {
    # Meltdown splits (1 → 5)
    'meltdown_handling': [
        'meltdown_home',
        'meltdown_public_market',
        'meltdown_noise_triggered',
        'meltdown_transition',
        'meltdown_after_school'
    ],
    
    # Aggression splits (1 → 4)
    'aggression_handling': [
        'aggression_hitting',
        'aggression_biting',
        'aggression_throwing_objects',
        'aggression_hurting_siblings'
    ],
    
    # Feeding splits (1 → 4)
    'feeding_issues': [
        'feeding_refusal',
        'feeding_picky_eating',
        'feeding_not_chewing',
        'feeding_only_liquids'
    ],
    
    # Self-injury splits (1 → 3)
    'self_injury_behavior': [
        'self_injury_head_banging',
        'self_injury_biting_self',
        'self_injury_scratching'
    ],
    
    # Sleep splits (1 → 3)
    'sleep_problems': [
        'sleep_wont_sleep',
        'sleep_waking_night',
        'sleep_early_morning'
    ],
    
    # Communication splits (1 → 3)
    'communication_support': [
        'communication_not_talking',
        'communication_regression',
        'communication_cannot_express'
    ],
    
    # Sensory splits (1 → 4)
    'sensory_overload': [
        'sensory_noise_sensitivity',
        'sensory_crowd_overload',
        'sensory_light_sensitivity',
        'sensory_touch_aversion'
    ],
    
    # School splits (1 → 3)
    'school_support': [
        'school_refusing_go',
        'school_behavior_problems',
        'school_learning_difficulties'
    ],
    
    # Daily routine splits (1 → 4)
    'routine_management': [
        'routine_bathing_refusal',
        'routine_dressing_problems',
        'routine_brushing_teeth',
        'routine_change_resistance'
    ]
}

# Calculate new total
original_count = len(current_intents)
intents_to_split = len(intent_splits)
new_intents_from_splits = sum(len(splits) for splits in intent_splits.values())
intents_to_keep = original_count - intents_to_split
total_new_intents = intents_to_keep + new_intents_from_splits

print(f"\nIntent transformation:")
print(f"  Original: {original_count} intents")
print(f"  Intents to split: {intents_to_split}")
print(f"  New intents from splits: {new_intents_from_splits}")
print(f"  Intents to keep as-is: {intents_to_keep}")
print(f"  Total new intents: {total_new_intents}")

if total_new_intents < 70:
    print(f"\n  Need {70 - total_new_intents} more intents to reach 70")
    print("  Will add common missing scenarios...")

print("\n[3/3] Creating new dataset structure...")
print("This will take a few minutes...")

# For now, create the structure
# Full implementation would require detailed pattern and response creation

new_dataset = {
    "intents": []
}

print("\nDataset structure created")
print("="*80)
print("\nNOTE: This is a planning script.")
print("Full dataset creation requires:")
print("1. Detailed pattern generation for each new intent")
print("2. Custom responses for each specific situation")
print("3. Quality review and testing")
print("\nEstimated time for full creation: 4-6 hours")
print("="*80)
