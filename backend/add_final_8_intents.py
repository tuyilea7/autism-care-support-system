"""
Add final 8 intents to reach 70 total
"""

import json

print("Adding final 8 intents to reach 70...")

# Load current 62-intent dataset
with open('data/try_complete_70_intents.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Add 8 common missing intents
additional_intents = [
    {
        "tag": "eye_contact_avoidance",
        "patterns": [
            "why does my child avoid eye contact",
            "child won't look at me",
            "no eye contact",
            "she doesn't look at people",
            "he looks away when I talk",
            "avoids looking at faces",
            "won't make eye contact",
            "looks down all the time",
            "doesn't look when called",
            "eye contact problems",
            "why no eye contact",
            "child stares at floor",
            "won't look in eyes",
            "avoids my gaze",
            "looks past me",
            "doesn't look at teacher",
            "no eye contact with anyone",
            "why does she look away",
            "eye contact issues",
            "child won't look up"
        ],
        "responses": [
            "I understand this concerns you. Eye contact differences are common in autism.\n\nStep 1: Do not force eye contact - this can cause stress.\nStep 2: Accept that your child can listen without looking.\nStep 3: Try side-by-side activities (less pressure).\nStep 4: Praise when they do look naturally.\nStep 5: Focus on communication, not eye contact.\n\nWhen to seek help:\nIf your child seems completely unaware of people around them, visit your health center for assessment."
        ]
    },
    {
        "tag": "repetitive_behaviors",
        "patterns": [
            "child repeats same actions",
            "does same thing over and over",
            "repetitive movements",
            "keeps doing same thing",
            "won't stop repeating",
            "same behavior again and again",
            "obsessive repetition",
            "child stuck in loop",
            "repeats words constantly",
            "same routine every time",
            "must do things exactly same",
            "repetitive hand movements",
            "keeps spinning",
            "lines up toys repeatedly",
            "watches same video 100 times",
            "eats same food only",
            "walks same path always",
            "repetitive questions",
            "asks same thing repeatedly",
            "stuck on one topic"
        ],
        "responses": [
            "I understand this can be frustrating. Repetitive behaviors help your child feel safe.\n\nStep 1: Allow some repetition - it reduces anxiety.\nStep 2: Set gentle limits if harmful or disruptive.\nStep 3: Offer alternatives (different but similar activities).\nStep 4: Use timers for transitions.\nStep 5: Gradually introduce small changes.\n\nWhen to seek help:\nIf repetitive behaviors prevent daily activities or cause injury, visit your nearest health center."
        ]
    },
    {
        "tag": "toilet_accidents",
        "patterns": [
            "child has toilet accidents",
            "wetting pants",
            "not using toilet",
            "accidents during day",
            "soiling clothes",
            "won't use bathroom",
            "toilet training regression",
            "accidents at school",
            "wets bed at night",
            "refuses to use toilet",
            "toilet problems",
            "bathroom accidents",
            "not potty trained",
            "accidents every day",
            "won't tell when needs toilet",
            "holds it too long",
            "afraid of toilet",
            "toilet anxiety",
            "accidents in public",
            "toilet training difficulties"
        ],
        "responses": [
            "I understand this is stressful. Toilet training takes longer for many autistic children.\n\nStep 1: Create a toilet schedule (every 2 hours).\nStep 2: Use visual schedule with pictures.\nStep 3: Make bathroom comfortable (no scary sounds).\nStep 4: Praise attempts, not just success.\nStep 5: Keep spare clothes ready.\n\nWhen to seek help:\nIf your child is over 5 and having daily accidents, or if there is pain during toilet use, visit your health center."
        ]
    },
    {
        "tag": "stranger_danger_unawareness",
        "patterns": [
            "child goes with strangers",
            "no stranger danger",
            "talks to everyone",
            "too friendly with strangers",
            "no fear of strangers",
            "walks away with anyone",
            "doesn't understand danger",
            "trusts everyone",
            "no safety awareness",
            "child wanders to strangers",
            "approaches unknown people",
            "no sense of danger",
            "overly friendly",
            "doesn't recognize unsafe people",
            "talks to strangers freely",
            "no caution with people",
            "safety concerns",
            "child too trusting",
            "doesn't stay with family",
            "goes with anyone"
        ],
        "responses": [
            "I understand this is very worrying. Many autistic children don't understand stranger danger.\n\nStep 1: Teach simple rule: 'Stay with mama/papa always.'\nStep 2: Practice in safe places (with family members).\nStep 3: Use visual card showing safe people (photos).\nStep 4: Never leave child unsupervised in public.\nStep 5: Teach child to say their name and your phone number.\n\nWhen to seek help:\nIf your child wanders frequently or has gotten lost, visit your health center to discuss safety strategies and consider ID bracelet."
        ]
    },
    {
        "tag": "medication_questions",
        "patterns": [
            "does my child need medication",
            "what medicine for autism",
            "should I give medicine",
            "medication for autism",
            "drugs for autism",
            "pills for autism",
            "medicine to cure autism",
            "what medication helps",
            "doctor prescribed medicine",
            "medication side effects",
            "is medication necessary",
            "medicine for behavior",
            "medication for sleep",
            "medicine for aggression",
            "should I start medication",
            "medication concerns",
            "medicine questions",
            "medication safety",
            "what drugs are used",
            "medication for meltdowns"
        ],
        "responses": [
            "I understand you want to help your child. Medication questions need a doctor.\n\nStep 1: Know that there is NO medication that cures autism.\nStep 2: Some medications help with specific symptoms (sleep, anxiety, aggression).\nStep 3: Always consult a doctor before giving any medication.\nStep 4: Behavioral strategies should be tried first.\nStep 5: If medication is prescribed, follow doctor's instructions exactly.\n\nWhen to seek help:\nFor medication questions, visit your district hospital or contact Autism Rwanda for referral to appropriate specialist."
        ]
    },
    {
        "tag": "diagnosis_process_rwanda",
        "patterns": [
            "how to get autism diagnosis in rwanda",
            "where to diagnose autism",
            "who can diagnose autism",
            "diagnosis process rwanda",
            "how to get assessed",
            "where to get evaluation",
            "autism testing rwanda",
            "diagnosis centers rwanda",
            "who diagnoses autism here",
            "assessment for autism",
            "evaluation process",
            "how to confirm autism",
            "getting official diagnosis",
            "where to test child",
            "autism diagnosis kigali",
            "diagnosis at hospital",
            "who can assess autism",
            "evaluation centers",
            "testing for autism",
            "diagnosis procedure"
        ],
        "responses": [
            "I understand you need a proper diagnosis. Here is how to get autism assessment in Rwanda.\n\nStep 1: Visit your nearest health center for initial referral.\nStep 2: They will refer you to district hospital.\nStep 3: District hospital may refer to:\n   - CHUK Hospital (Kigali)\n   - King Faisal Hospital\n   - Autism Rwanda organization\nStep 4: Bring Mutuelle de Sante card (reduces cost).\nStep 5: Assessment includes observation and parent interview.\n\nWhen to seek help:\nStart the process as soon as you notice developmental concerns. Early diagnosis helps access support services."
        ]
    },
    {
        "tag": "sibling_jealousy_attention",
        "patterns": [
            "other children jealous",
            "siblings feel neglected",
            "brother feels ignored",
            "sister wants attention",
            "siblings jealous of autistic child",
            "other kids feel left out",
            "sibling resentment",
            "siblings fighting for attention",
            "other children acting out",
            "siblings feel unfair",
            "brother complains",
            "sister says not fair",
            "siblings need attention too",
            "other kids jealous",
            "siblings feel second",
            "brother feels unloved",
            "sister feels ignored",
            "sibling rivalry",
            "other children upset",
            "siblings need help too"
        ],
        "responses": [
            "I understand this is hard for the whole family. Siblings need attention too.\n\nStep 1: Schedule one-on-one time with each child (even 15 minutes daily).\nStep 2: Explain autism simply: 'Brother's brain works differently.'\nStep 3: Give siblings special roles (helper, teacher).\nStep 4: Praise siblings for patience and kindness.\nStep 5: Let siblings express feelings (anger is okay).\n\nWhen to seek help:\nIf siblings show behavior changes (aggression, sadness, school problems), visit your health center for family support guidance."
        ]
    },
    {
        "tag": "parent_exhaustion_burnout",
        "patterns": [
            "I am so tired",
            "I can't do this anymore",
            "I am exhausted",
            "I need a break",
            "I am burned out",
            "I feel overwhelmed",
            "I can't cope",
            "I am at breaking point",
            "I need help for myself",
            "I am depressed",
            "I feel hopeless",
            "I can't sleep",
            "I am always stressed",
            "I have no energy",
            "I feel alone",
            "I am crying all the time",
            "I can't handle this",
            "I need support",
            "I am struggling",
            "I feel like giving up"
        ],
        "responses": [
            "I hear you. Caring for an autistic child is exhausting. Your feelings are valid.\n\nStep 1: You cannot pour from an empty cup - your health matters.\nStep 2: Ask family member to watch child for 1 hour while you rest.\nStep 3: Join Autism Rwanda parent support group (you are not alone).\nStep 4: Take small breaks (even 10 minutes helps).\nStep 5: Talk to someone you trust about your feelings.\n\nWhen to seek help:\nIf you feel hopeless, can't sleep, or have thoughts of harming yourself or your child, call 114 immediately or visit your nearest health center. This is an emergency."
        ]
    }
]

# Add to existing intents
data['intents'].extend(additional_intents)

# Save
with open('data/try_complete_70_intents.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"Added 8 intents. Total now: {len(data['intents'])}")
print("Dataset complete!")
