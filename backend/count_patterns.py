import json

with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

total_patterns = sum(len(intent['patterns']) for intent in data['intents'])
print(f"Current: {len(data['intents'])} intents, {total_patterns} patterns")
