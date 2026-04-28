import json

with open('data/autism_care.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']
print(f"Current intents: {len(intents)}\n")

for i, intent in enumerate(intents, 1):
    print(f"{i:2d}. {intent['tag']:40s} ({len(intent['patterns'])} patterns)")
