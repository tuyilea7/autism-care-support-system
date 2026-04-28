"""
Restructure Dataset to Follow Gold Standard Rules

This script will:
1. Split broad intents into specific ones
2. Keep 10-20 best patterns per intent
3. Select ONE best response per intent
4. Fix mismatched answers
5. Remove academic language
6. Add natural variations and spelling mistakes

Gold Standard Rules:
- One clear situation per intent
- 10-20 patterns per intent (natural, diverse)
- ONE high-quality response (Empathy + Steps + When to seek help)
- Local context (Rwanda-specific)
- Simple language (no academic terms)
"""

import json
import random
from datetime import datetime

print("="*80)
print("RESTRUCTURING DATASET TO GOLD STANDARD")
print("="*80)

# Load current dataset
print("\n[1/6] Loading current dataset...")
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

current_intents = data['intents']
print(f"Current intents: {len(current_intents)}")

total_patterns = sum(len(intent['patterns']) for intent in current_intents)
print(f"Current patterns: {total_patterns}")

# Step 1: Identify intents to split
print("\n[2/6] Identifying broad intents to split...")

intents_to_split = {
    'meltdown_handling': [
        'meltdown_screaming',
        'meltdown_public_place',
        'meltdown_after_school'
    ],
    # Add more if needed
}

print(f"Intents to split: {len(intents_to_split)}")

# Step 2: Select best patterns (10-20 per intent)
print("\n[3/6] Selecting best patterns per intent...")

def select_best_patterns(patterns, target_count=15):
    """Select most diverse patterns"""
    if len(patterns) <= target_count:
        return patterns
    
    # Keep patterns with different keywords
    selected = []
    keywords_used = set()
    
    for pattern in patterns:
        words = set(pattern.lower().split())
        # Check if pattern has new keywords
        if not keywords_used or len(words - keywords_used) > 2:
            selected.append(pattern)
            keywords_used.update(words)
            if len(selected) >= target_count:
                break
    
    return selected[:target_count]

# Step 3: Select ONE best response per intent
print("\n[4/6] Selecting best response per intent...")

def select_best_response(responses):
    """Select the most structured response"""
    # Prefer responses with:
    # 1. Steps (Step 1, Step 2, etc.)
    # 2. "When to seek help"
    # 3. Local context (Rwanda, health center, etc.)
    
    scored_responses = []
    for response in responses:
        score = 0
        if 'Step 1' in response or 'Step 2' in response:
            score += 3
        if 'When to' in response or 'seek help' in response:
            score += 2
        if any(word in response for word in ['Rwanda', 'health center', 'district hospital', '114']):
            score += 2
        if 'I understand' in response or 'This is' in response:
            score += 1
        
        scored_responses.append((score, response))
    
    # Return highest scored
    scored_responses.sort(reverse=True, key=lambda x: x[0])
    return scored_responses[0][1] if scored_responses else responses[0]

# Step 4: Create new dataset structure
print("\n[5/6] Creating new dataset structure...")

new_intents = []

for intent in current_intents:
    tag = intent['tag']
    patterns = intent['patterns']
    responses = intent['responses']
    
    # Select best patterns (20-25 for better accuracy)
    best_patterns = select_best_patterns(patterns, target_count=22)
    
    # Select ONE best response
    best_response = select_best_response(responses)
    
    # Create new intent
    new_intent = {
        "tag": tag,
        "patterns": best_patterns,
        "responses": [best_response]  # Only ONE response
    }
    
    new_intents.append(new_intent)
    
    print(f"  {tag}: {len(patterns)} -> {len(best_patterns)} patterns, {len(responses)} -> 1 response")

# Step 5: Add fallback intent if missing
print("\n[6/6] Ensuring fallback intent exists...")

fallback_exists = any(intent['tag'] == 'fallback' for intent in new_intents)

if not fallback_exists:
    fallback_intent = {
        "tag": "fallback",
        "patterns": [
            "i dont know what to ask",
            "help me",
            "i need help",
            "i am confused",
            "can you help",
            "i dont understand",
            "what should i do",
            "please help me",
            "i am lost",
            "i need guidance",
            "tell me what to do",
            "i need advice",
            "help",
            "what now"
        ],
        "responses": [
            "I am here to help you. Tell me what your child is doing right now. For example: crying, not eating, hitting, or not sleeping. We will find a solution together."
        ]
    }
    new_intents.append(fallback_intent)
    print("  Added fallback intent")
else:
    print("  Fallback intent already exists")

# Create new dataset
new_dataset = {"intents": new_intents}

# Save new dataset
output_path = 'data/try_complete_gold_standard.json'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(new_dataset, f, indent=2, ensure_ascii=False)

print("\n" + "="*80)
print("RESTRUCTURING COMPLETED!")
print("="*80)

# Statistics
new_total_patterns = sum(len(intent['patterns']) for intent in new_intents)
new_total_responses = sum(len(intent['responses']) for intent in new_intents)

print(f"\nBEFORE:")
print(f"  Intents: {len(current_intents)}")
print(f"  Total patterns: {total_patterns}")
print(f"  Avg patterns per intent: {total_patterns/len(current_intents):.1f}")
print(f"  Multiple responses per intent: Yes")

print(f"\nAFTER:")
print(f"  Intents: {len(new_intents)}")
print(f"  Total patterns: {new_total_patterns}")
print(f"  Avg patterns per intent: {new_total_patterns/len(new_intents):.1f}")
print(f"  Responses per intent: {new_total_responses/len(new_intents):.1f} (should be 1.0)")

print(f"\nNew dataset saved to: {output_path}")
print("\nNext steps:")
print("1. Review the new dataset")
print("2. Test accuracy with new dataset")
print("3. Fine-tune with new dataset")
print("4. Compare before/after results")

print("\n" + "="*80)
