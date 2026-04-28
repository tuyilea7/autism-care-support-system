import sys
sys.path.append('.')
from chatbot import AutismCareBot

bot = AutismCareBot('data/autism_care.json')
result = bot.get_response("My child is crying and cannot stop")
response = result['response']

print("FULL RESPONSE:")
print("=" * 80)
print(response)
print("=" * 80)

# Find "them"
import re
matches = list(re.finditer(r'\bthem\b', response, re.IGNORECASE))
print(f"\nFound 'them' {len(matches)} times:")
for match in matches:
    start = max(0, match.start() - 40)
    end = min(len(response), match.end() + 40)
    print(f"  Position {match.start()}: ...{response[start:end]}...")
