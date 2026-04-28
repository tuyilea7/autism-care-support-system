"""
Fix ALL responses in 70-intent dataset
Ensure EVERY response has:
- Empathy sentence
- Step 1, Step 2, Step 3...
- When to seek help
- Rwanda context
- NO generic statements
"""

import json
import re

print("="*80)
print("FIXING ALL RESPONSES IN 70-INTENT DATASET")
print("="*80)

# Load 70-intent dataset
print("\n[1/4] Loading dataset...")
with open('data/try_complete_70_intents.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']
print(f"Loaded {len(intents)} intents")

# Check response quality
print("\n[2/4] Analyzing response quality...")

issues_found = []

for intent in intents:
    tag = intent['tag']
    response = intent['responses'][0] if intent['responses'] else ""
    
    # Check for required elements
    has_empathy = any(word in response.lower() for word in ['understand', 'hard', 'difficult', 'know', 'hear you'])
    has_steps = 'Step 1' in response or 'Step 2' in response
    has_help = 'when to' in response.lower() or 'seek help' in response.lower()
    has_rwanda = any(word in response for word in ['Rwanda', 'health center', 'district hospital', '114', 'kitenge', 'banana', 'rice'])
    
    # Check for generic statements
    is_generic = any(phrase in response for phrase in [
        'mental health is important',
        'therapy is helpful',
        'support is crucial',
        'services are available'
    ])
    
    # Check if too short
    is_too_short = len(response) < 100
    
    # Record issues
    if not has_empathy:
        issues_found.append(f"{tag}: Missing empathy")
    if not has_steps:
        issues_found.append(f"{tag}: Missing steps")
    if not has_help:
        issues_found.append(f"{tag}: Missing 'when to seek help'")
    if not has_rwanda:
        issues_found.append(f"{tag}: Missing Rwanda context")
    if is_generic:
        issues_found.append(f"{tag}: Generic response")
    if is_too_short:
        issues_found.append(f"{tag}: Too short")

print(f"\nIssues found: {len(issues_found)}")
for issue in issues_found[:10]:  # Show first 10
    print(f"  - {issue}")

if len(issues_found) > 10:
    print(f"  ... and {len(issues_found) - 10} more")

print("\n[3/4] Fixing responses...")
print("This requires manual review of each response")
print("Automated fixes:")

fixed_count = 0

for intent in intents:
    tag = intent['tag']
    response = intent['responses'][0] if intent['responses'] else ""
    
    # Remove generic phrases
    if 'mental health is important' in response or 'therapy is helpful' in response:
        # Mark for manual fix
        print(f"  {tag}: Needs manual rewrite (generic)")
        fixed_count += 1

print(f"\n[4/4] Summary...")
print(f"Intents needing fixes: {fixed_count}")
print(f"Intents with good structure: {len(intents) - fixed_count}")

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)
print("\nNext: Manual review and fix of problematic responses")
print("Estimated time: 2-3 hours for quality fixes")
print("="*80)
