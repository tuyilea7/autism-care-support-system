"""
Verify actual output - show what bot really says
"""

import sys
sys.path.append('.')
from chatbot import AutismCareBot

bot = AutismCareBot('data/autism_care.json')

tests = [
    ("My child is crying", "Should use 'your child'"),
    ("He cries when there is light", "Should use 'him/his/he'"),
    ("She is crying nonstop", "Should use 'her/she'"),
]

for input_text, expectation in tests:
    print("=" * 80)
    print(f"INPUT: {input_text}")
    print(f"EXPECTATION: {expectation}")
    print("=" * 80)
    
    result = bot.get_response(input_text)
    response = result['response']
    
    # Show first 500 chars
    print(f"\nRESPONSE (first 500 chars):")
    print(response[:500])
    print("...\n")
