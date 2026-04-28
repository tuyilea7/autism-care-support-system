import json

# Load production dataset
with open('data/autism_care.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']

print(f"✅ PRODUCTION DATASET VERIFICATION")
print(f"=" * 60)
print(f"\nTotal intents: {len(intents)}")
print(f"\nIntent Summary:")
print(f"-" * 60)

total_patterns = 0
for i, intent in enumerate(intents, 1):
    tag = intent['tag']
    patterns = len(intent['patterns'])
    responses = len(intent['responses'])
    total_patterns += patterns
    print(f"{i:2}. {tag:30} {patterns:4} patterns, {responses} responses")

print(f"-" * 60)
print(f"Total patterns: {total_patterns}")
print(f"\n✅ Dataset loaded successfully!")
