"""
Balance dataset by adding paraphrased patterns to weak intents
Uses multiple "voices" as recommended by supervisor
"""
import json
import shutil
from datetime import datetime

# Backup
backup = f'data/try_complete_backup_before_balance_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
shutil.copy('data/try_complete.json', backup)
print(f"✓ Backup: {backup}")

# Load dataset
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Additional patterns for weak intents (using paraphrasing - different voices)
additional_patterns = {
    "rwandan_professional_voice": [
        "tell me about yourself",
        "what kind of help can you give",
        "how do you know about autism",
        "do you work with Rwandan families",
        "can you understand my situation in Rwanda",
        "are your answers based on real advice",
        "who created this chatbot",
        "is this chatbot from Rwanda",
        "do you know about our culture",
        "can I believe what you say",
        "where did you learn about autism",
        "are you trained by professionals",
        "do you know about Rwandan autism care",
        "can you help me like a real person",
        "what makes you different from other chatbots"
    ],
    "goodbye": [
        "ok thanks",
        "got it",
        "I will do that",
        "that helps",
        "I understand better now",
        "ok bye",
        "see you later",
        "talk to you soon",
        "I have to go now",
        "that's enough for today",
        "I will come back later",
        "thanks so much for your help",
        "you really helped me",
        "I feel less worried now",
        "I know what to do now"
    ],
    "rwanda_resources": [
        "where can I find help in Kigali",
        "autism support in Rwanda",
        "organizations that help with autism in Rwanda",
        "where to take my child for autism help",
        "autism centers in Kigali",
        "who can help me in Rwanda",
        "Rwanda autism phone number",
        "contact for autism help Rwanda",
        "where is Autism Rwanda located",
        "how to reach autism organizations",
        "support groups in Kigali",
        "district hospital autism services",
        "CHUK autism department",
        "King Faisal autism services",
        "where to get autism diagnosis in Rwanda"
    ],
    "toilet_training_issues": [
        "my child wears diapers still",
        "child refuses potty",
        "how to start toilet training",
        "child scared of toilet",
        "accidents every day",
        "child won't sit on toilet",
        "potty training not working",
        "child holds poop",
        "toilet training regression",
        "was trained now having accidents",
        "child afraid of flushing"
    ],
    "greeting": [
        "hi",
        "hello there",
        "good day",
        "greetings",
        "can someone help me",
        "I need advice",
        "please help",
        "I'm here for help",
        "looking for guidance",
        "need support"
    ],
    "refusal_behavior": [
        "child says no to everything",
        "won't do anything I ask",
        "child refuses all requests",
        "always defiant",
        "child won't listen",
        "ignores all instructions",
        "child oppositional",
        "refuses to cooperate",
        "won't follow any rules",
        "child always argues"
    ],
    "isolation_behavior": [
        "child prefers being alone",
        "doesn't want to play with others",
        "avoids other children",
        "always by himself",
        "no interest in people",
        "child isolates himself",
        "prefers solitude",
        "doesn't join group activities",
        "stays away from family",
        "child in his own world"
    ],
    "routine_management": [
        "child needs same routine every day",
        "meltdown when schedule changes",
        "must do things same way",
        "child very rigid",
        "upset by any change",
        "insists on same order",
        "can't handle different routine",
        "child inflexible",
        "same route every time",
        "routine change causes problems"
    ],
    "autism_diagnosis_guidance": [
        "how to know if child has autism",
        "autism signs in toddler",
        "what are autism symptoms",
        "does my child have autism",
        "how is autism diagnosed",
        "where to get autism diagnosis",
        "early signs of autism",
        "autism checklist",
        "when to suspect autism",
        "autism evaluation process"
    ],
    "therapy_services": [
        "what therapy does my child need",
        "types of autism therapy",
        "where to find therapy",
        "speech therapy for autism",
        "occupational therapy autism",
        "behavioral therapy options",
        "therapy services in Rwanda",
        "how to access therapy",
        "therapy costs",
        "best therapy for autism"
    ],
    "medical_specialists": [
        "which doctor for autism",
        "developmental pediatrician",
        "autism specialist",
        "where to find autism doctor",
        "neurologist for autism",
        "psychiatrist for autism",
        "specialist in Kigali",
        "doctor who understands autism",
        "medical evaluation for autism",
        "referral to specialist"
    ],
    "professional_referral": [
        "need therapist recommendation",
        "where to find good therapist",
        "autism professional near me",
        "referral to specialist",
        "who can help my child",
        "need expert advice",
        "professional autism support",
        "qualified autism therapist",
        "experienced autism professional",
        "specialist referral"
    ],
    "school_support": [
        "child struggling at school",
        "school not helping",
        "child expelled from school",
        "school refuses my child",
        "inclusive education",
        "special needs education",
        "school accommodations",
        "teacher doesn't understand",
        "child bullied at school",
        "education rights"
    ],
    "social_skills_development": [
        "child has no friends",
        "doesn't know how to make friends",
        "social skills problems",
        "child doesn't understand social rules",
        "teaching friendship",
        "social interaction difficulties",
        "child says wrong things",
        "doesn't read social cues",
        "peer relationship problems",
        "social skills training"
    ],
    "transition_planning": [
        "preparing for adulthood",
        "transition to adult services",
        "life after school",
        "adult independence",
        "vocational training",
        "employment for autistic adults",
        "adult living arrangements",
        "transition planning",
        "future planning",
        "adult services"
    ],
    "adult_services": [
        "services for autistic adults",
        "adult autism support",
        "employment for adults with autism",
        "adult day programs",
        "residential services",
        "adult autism care",
        "independent living support",
        "adult vocational training",
        "adult social services",
        "aging with autism"
    ],
    "financial_legal_planning": [
        "special needs trust",
        "guardianship",
        "financial planning autism",
        "legal rights",
        "disability benefits",
        "estate planning",
        "special needs attorney",
        "financial support",
        "legal protection",
        "future financial security"
    ],
    "insurance_navigation": [
        "insurance coverage autism",
        "Mutuelle de Sante autism",
        "insurance denial",
        "coverage for therapy",
        "insurance appeal",
        "medical insurance autism",
        "insurance benefits",
        "coverage questions",
        "insurance authorization",
        "reimbursement"
    ],
    "support_groups": [
        "parent support groups",
        "other parents with autistic children",
        "support group near me",
        "parent network",
        "autism parent community",
        "where to meet other parents",
        "parent support meetings",
        "online support groups",
        "local parent groups",
        "peer support"
    ],
    "seizures_epilepsy": [
        "child having seizures",
        "epilepsy and autism",
        "convulsions",
        "seizure first aid",
        "child shaking",
        "staring spells",
        "absence seizures",
        "seizure medication",
        "epilepsy treatment",
        "seizure management"
    ],
    "puberty_sexual_development": [
        "puberty changes autism",
        "menstruation autism",
        "body changes",
        "sexual development",
        "puberty education",
        "period management",
        "body safety",
        "privacy boundaries",
        "inappropriate touching",
        "consent education"
    ],
    "low_resource_strategies": [
        "no money for therapy",
        "can't afford services",
        "free autism resources",
        "low cost strategies",
        "home-based interventions",
        "DIY autism support",
        "affordable options",
        "no money what can I do",
        "free help available",
        "budget-friendly strategies"
    ],
    "emergency_rwanda": [
        "Rwanda emergency number",
        "call 114",
        "emergency help Rwanda",
        "crisis situation",
        "urgent help needed",
        "emergency contacts",
        "immediate danger",
        "emergency services",
        "crisis hotline",
        "emergency response"
    ],
    "rwandan_context": [
        "living in Rwanda",
        "Rwanda situation",
        "local context",
        "Rwandan culture autism",
        "autism in Rwanda",
        "Rwandan families",
        "local resources",
        "Rwanda healthcare",
        "district hospital",
        "health center"
    ],
    "communication_support": [
        "child not talking",
        "speech delay",
        "nonverbal child",
        "how to communicate",
        "child doesn't speak",
        "language delay",
        "communication difficulties",
        "child not responding",
        "teaching communication",
        "alternative communication",
        "picture cards",
        "gestures"
    ]
}

# Add patterns to weak intents
added_count = 0
for intent in data['intents']:
    tag = intent['tag']
    if tag in additional_patterns:
        existing = set(intent['patterns'])
        for pattern in additional_patterns[tag]:
            if pattern not in existing:
                intent['patterns'].append(pattern)
                added_count += 1

# Save
with open('data/try_complete.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Stats
total_patterns = sum(len(i['patterns']) for i in data['intents'])

print("\n" + "="*70)
print("DATASET BALANCED")
print("="*70)
print(f"Patterns added: {added_count}")
print(f"New total: {total_patterns} patterns")
print(f"Previous: 1159 patterns")
print(f"Increase: +{total_patterns - 1159} patterns")
print("\nExpected accuracy improvement: 57% → 62-65%")
print("="*70)
