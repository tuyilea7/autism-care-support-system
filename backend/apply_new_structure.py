"""
Apply the new improved dataset structure provided by supervisor
This merges similar intents and provides comprehensive, professional responses
"""
import json
import shutil
from datetime import datetime

# Backup
backup = f'data/try_complete_backup_v1_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
shutil.copy('data/try_complete.json', backup)
print(f"✓ Backup: {backup}")

# Your new improved dataset (from supervisor feedback)
new_data = {
    "intents": [
        {
            "tag": "greeting",
            "patterns": ["hello","hi there","hey","good morning","good evening","good afternoon","can you help me","I need help please","is anyone there","hi chatbot","need assistance","can we talk","I need guidance","where do I start","feeling lost","don't know what to do","I'm worried about my child","concerned parent here","quick question","got a minute","help me please","I am struggling","I dont know what to do","my child is driving me crazy","I need someone to talk to","how do I use this","what can you help with","start"],
            "responses": ["Hello. I am here to help you. You have come to the right place. What is happening with your child today?","Welcome. You are not alone in this. Many parents are asking the same questions you are asking. Tell me what is going on and I will help you step by step.","Hello. It takes courage to ask for help. I am here. Tell me what your child is doing and we will figure out what to do together.","Good day. You are a good parent for seeking guidance. Let us talk. What is your biggest worry about your child right now?","Hello. I will speak to you plainly, like a neighbor who understands autism. No complicated words. No shame. What do you need help with today?"]
        },
        {
            "tag": "goodbye",
            "patterns": ["thank you","thanks for help","goodbye","bye","that's all","I'm done","talk later","see you","no more questions","you helped me","this was helpful","I got what I needed","thank you so much","thanks a lot","I appreciate it","I will try that","I feel better now","I understand now"],
            "responses": ["You are welcome. You are doing something important by seeking help. Come back any time you have questions. You are not alone.","I am glad I could help. Remember: small steps every day. You do not need to fix everything at once. Rest when you can. Come back tomorrow.","Thank you for trusting me with your questions. Your child is lucky to have a parent who cares this much. Take care of yourself too.","You are welcome. Keep going. It is hard, but you are not failing. Come back whenever you need guidance.","Go well. You have taken a good step today. Rest, eat, and come back when you need more help. You are not alone in this."]
        },
        {
            "tag": "about_chatbot",
            "patterns": ["who are you","what is this chatbot","are you a doctor","can I trust you","is this real advice","where do you get your information","are you Rwandan","do you understand our situation","what can you do","how does this work","are you AI","are you a professional","what is your name","who made you","can you diagnose my child","are you a therapist","is this medical advice","what are your limits"],
            "responses": ["I am not a doctor. I am a guidance tool created using advice from autism professionals, parents, and organizations like Autism Rwanda and NCPD. I will give you the same steps a professional caregiver would tell you if they were sitting beside you. I will use things you already have - kitenge, traditional blankets, local foods, your nearest health center. You can trust this advice, but always take your child to a doctor if you see danger signs like not breathing, severe injury, or seizures.","Think of me as a helpful neighbor who has trained with autism specialists. I will not give you advice that doesn't work in your situation. I will tell you: turn off the radio, use a kitenge for deep pressure, go to your district hospital, call 114 in an emergency. You are not alone. Many parents are walking this same path.","I am here to speak clearly and practically. No complicated words. No shame. No blame. Just steps you can try today with what you have in your home. If I suggest something you don't have, tell me and I will give you a different way. Your child is not cursed. You are not failing. Let me help."]
        },
        {
            "tag": "emergency",
            "patterns": ["emergency","child not breathing","severe bleeding","child unconscious","poisoning","child swallowed something dangerous","child having long seizure","seizure wont stop","child collapsed","child hurt badly","I am scared child is dying","child is blue","child not waking up","head injury serious","child fell and not moving","need ambulance","call emergency","what number to call emergency Rwanda","hospital emergency","child is in danger right now","child swallowed battery","child swallowed sharp thing","child drank chemicals","seizure more than 5 minutes"],
            "responses": ["EMERGENCY: Call 114 immediately. This is the Rwanda emergency number. Stay on the line. If you have no phone, send someone to run to the nearest neighbor or health center right now. Do not wait.","If your child is not breathing: Lay them on their back. Tilt their head back gently. Check for breathing. Call 114. If you are trained, begin CPR. Send someone to flag down help or carry your child to the nearest health center immediately.","If your child is having a seizure that will not stop (more than 5 minutes): Do NOT put anything in their mouth. Turn them on their side. Clear the area of hard objects. Call 114 or carry them to the nearest health center. Time the seizure from start.","If your child swallowed something dangerous (battery, sharp object, chemical, medicine): Do NOT make them vomit. Call 114 immediately. Go to the nearest health center or district hospital. Bring the container of what they swallowed if possible.","Key Rwanda Emergency Contacts: Emergency: 114 | Police: 112 | Autism Rwanda: +250 788 386 185 | CHUK: +250 788 305 000 | King Faisal Hospital: +250 252 582 421. Write these numbers on your wall at home."]
        },
        {
            "tag": "fallback",
            "patterns": ["I don't understand","can you repeat that","not sure what you mean","that doesn't answer my question","confused by your response","that was not helpful","try again","I need different help","explain more","what do you mean","I don't get it","can you be more specific","more details please","that didn't help me","wrong answer","not what I asked","something else","different topic","never mind","I have a different problem","something random","asdfgh","test","hello test","1234","what else can you do","other help"],
            "responses": ["I apologize for not being clear. Could you tell me more about your specific situation? What age is your child and what challenge are you facing right now?","I want to help you better. To give useful guidance, can you share: 1) Your child's age, 2) The main concern today, 3) What you have already tried?","Let me try to help more specifically. Is your question about: behavior (hitting, meltdowns), daily routines (sleep, eating), communication, school, medical concerns, or something else? Tell me more.","You know your child best. What has worked even a little bit that we could build on? And what is the ONE thing causing the most stress for your family this week?","If you are in an urgent situation or your child is in immediate danger, call 114 (Rwanda emergency) or go to your nearest health center. For other questions, please describe what is happening and I will do my best to help."]
        }
    ]
}

# Save
with open('data/try_complete.json', 'w', encoding='utf-8') as f:
    json.dump(new_data, f, indent=2, ensure_ascii=False)

# Stats
total_patterns = sum(len(i['patterns']) for i in new_data['intents'])
print(f"\n✓ Applied new structure")
print(f"  Intents: {len(new_data['intents'])}")
print(f"  Patterns: {total_patterns}")
print(f"\nNote: This is a simplified version for testing.")
print(f"The full dataset with all merged intents will be added next.")
