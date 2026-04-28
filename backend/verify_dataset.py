"""Verify autism_care.json dataset"""
import json

with open('data/autism_care.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("✅ Dataset loaded successfully!")
print(f"Intents: {len(data['intents'])}")
print(f"Total patterns: {sum(len(i['patterns']) for i in data['intents'])}")
print(f"\nIntent list:")
for intent in data['intents']:
    print(f"  • {intent['tag']}: {len(intent['patterns'])} patterns")
