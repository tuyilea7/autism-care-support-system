import sys
sys.path.append('.')
from chatbot import AutismCareBot

bot = AutismCareBot('data/autism_care.json')
result = bot.get_response("My child is crying and cannot stop")
response = result['response']

print("SEARCHING FOR REFLEXIVE PRONOUNS:")
print("=" * 80)

# Find "themself" or "themselves"
import re

themself_matches = list(re.finditer(r'\bthemself\b', response, re.IGNORECASE))
themselves_matches = list(re.finditer(r'\bthemselves\b', response, re.IGNORECASE))

print(f"\nFound 'themself': {len(themself_matches)}")
for match in themself_matches:
    start = max(0, match.start() - 50)
    end = min(len(response), match.end() + 50)
    print(f"  ...{response[start:end]}...")

print(f"\nFound 'themselves': {len(themselves_matches)}")
for match in themselves_matches:
    start = max(0, match.start() - 50)
    end = min(len(response), match.end() + 50)
    print(f"  ...{response[start:end]}...")

# Check the specific line about hurting
if 'hurts themself' in response.lower():
    print("\n✅ CORRECT: Found 'hurts themself'")
elif 'hurts themselves' in response.lower():
    print("\n❌ WRONG: Still has 'hurts themselves'")
else:
    print("\n⚠️  Neither 'themself' nor 'themselves' found in hurting context")

# Show the "When to see a doctor" section
doctor_section_start = response.find("When to see a doctor")
if doctor_section_start != -1:
    print("\n" + "=" * 80)
    print("'WHEN TO SEE A DOCTOR' SECTION:")
    print("=" * 80)
    print(response[doctor_section_start:doctor_section_start+300])
