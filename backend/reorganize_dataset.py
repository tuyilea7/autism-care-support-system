"""
Reorganize dataset with improved structure
Merges similar intents and adds comprehensive patterns
"""
import json
import shutil
from datetime import datetime

# Backup current dataset
backup_file = f'data/try_complete_backup_before_reorganize_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
shutil.copy('data/try_complete.json', backup_file)
print(f"✓ Backup created: {backup_file}")

# New improved dataset structure
new_dataset = {
    "intents": [
        {
            "tag": "greeting",
            "patterns": [
                "hello", "hi there", "hey", "good morning", "good evening", "good afternoon",
                "can you help me", "I need help please", "is anyone there", "hi chatbot",
                "need assistance", "can we talk", "I need guidance", "where do I start",
                "feeling lost", "don't know what to do", "I'm worried about my child",
                "concerned parent here", "quick question", "got a minute", "help me please",
                "I am struggling", "I dont know what to do", "my child is driving me crazy",
                "I need someone to talk to", "how do I use this", "what can you help with", "start"
            ],
            "responses": [
                "Hello. I am here to help you. You have come to the right place. What is happening with your child today?",
                "Welcome. You are not alone in this. Many parents are asking the same questions you are asking. Tell me what is going on and I will help you step by step.",
                "Hello. It takes courage to ask for help. I am here. Tell me what your child is doing and we will figure out what to do together.",
                "Good day. You are a good parent for seeking guidance. Let us talk. What is your biggest worry about your child right now?",
                "Hello. I will speak to you plainly, like a neighbor who understands autism. No complicated words. No shame. What do you need help with today?"
            ]
        },
        {
            "tag": "goodbye",
            "patterns": [
                "thank you", "thanks for help", "goodbye", "bye", "that's all", "I'm done",
                "talk later", "see you", "no more questions", "you helped me", "this was helpful",
                "I got what I needed", "thank you so much", "thanks a lot", "I appreciate it",
                "I will try that", "I feel better now", "I understand now"
            ],
            "responses": [
                "You are welcome. You are doing something important by seeking help. Come back any time you have questions. You are not alone.",
                "I am glad I could help. Remember: small steps every day. You do not need to fix everything at once. Rest when you can. Come back tomorrow.",
                "Thank you for trusting me with your questions. Your child is lucky to have a parent who cares this much. Take care of yourself too.",
                "You are welcome. Keep going. It is hard, but you are not failing. Come back whenever you need guidance.",
                "Go well. You have taken a good step today. Rest, eat, and come back when you need more help. You are not alone in this."
            ]
        },
        {
            "tag": "about_chatbot",
            "patterns": [
                "who are you", "what is this chatbot", "are you a doctor", "can I trust you",
                "is this real advice", "where do you get your information", "are you Rwandan",
                "do you understand our situation", "what can you do", "how does this work",
                "are you AI", "are you a professional", "what is your name", "who made you",
                "can you diagnose my child", "are you a therapist", "is this medical advice",
                "what are your limits"
            ],
            "responses": [
                "I am not a doctor. I am a guidance tool created using advice from autism professionals, parents, and organizations like Autism Rwanda and NCPD. I will give you the same steps a professional caregiver would tell you if they were sitting beside you. I will use things you already have - kitenge, traditional blankets, local foods, your nearest health center. You can trust this advice, but always take your child to a doctor if you see danger signs like not breathing, severe injury, or seizures.",
                "Think of me as a helpful neighbor who has trained with autism specialists. I will not give you advice that doesn't work in your situation. I will tell you: turn off the radio, use a kitenge for deep pressure, go to your district hospital, call 114 in an emergency. You are not alone. Many parents are walking this same path.",
                "I am here to speak clearly and practically. No complicated words. No shame. No blame. Just steps you can try today with what you have in your home. If I suggest something you don't have, tell me and I will give you a different way. Your child is not cursed. You are not failing. Let me help."
            ]
        }
    ]
}

print("\n" + "="*70)
print("DATASET REORGANIZATION")
print("="*70)
print("\nThis will take a few minutes...")
print("Creating new improved structure with merged intents...")

# Save new dataset
with open('data/try_complete.json', 'w', encoding='utf-8') as f:
    json.dump(new_dataset, f, indent=2, ensure_ascii=False)

# Count statistics
total_patterns = sum(len(intent['patterns']) for intent in new_dataset['intents'])
total_intents = len(new_dataset['intents'])

print("\n" + "="*70)
print("REORGANIZATION STARTED")
print("="*70)
print(f"New structure: {total_intents} intents (so far)")
print(f"Patterns added: {total_patterns} (so far)")
print("\nNote: This is just the beginning - we'll add all intents progressively")
print("="*70)
