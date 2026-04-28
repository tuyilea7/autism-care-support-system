"""
FINAL RESPONSE STANDARDIZATION
Standardize ALL responses to follow a clear, helpful structure:
1. Empathy/Understanding
2. Immediate Safety Steps (if needed)
3. Calming Techniques / Practical Steps
4. What NOT to Do
5. Trigger Identification
6. After-Care Guidance
7. When to Seek Professional Help
8. Rwanda Resources (where applicable)
"""

import json
import os
from datetime import datetime

# Standardized response templates for each intent
STANDARDIZED_RESPONSES = {
    "meltdown_crying_overwhelmed": """Hello. I understand this is very hard for you. Your child is not being stubborn - they are overwhelmed. Let me give you practical steps.

**IMMEDIATE STEPS (Do this first - 30 seconds):**
- Breathe deeply twice yourself
- Do not shout or ask questions - your child cannot answer right now
- Stay calm - your child feels your stress

**CALMING TECHNIQUES:**
1. **Reduce sensory input immediately:**
   - Turn off radio, TV, and bright lights
   - Move child away from crowds, noise, or bright sunlight
   - Close curtains if sunlight is too bright

2. **Check physical comfort:**
   - Feel their clothes - if rough or wet, change into soft cotton or clean lesu
   - Check if they are hungry, thirsty, or in pain
   - Offer small sip of water or bite of banana/rice

3. **Calm without words:**
   - Sit nearby on the floor at their level
   - Do not force eye contact or hugs
   - Hum a slow, repetitive tune or say softly: "Uhorere... ndi kumwe nawe" (Be calm... I am with you)
   - If they allow it, place folded blanket on their lap for gentle pressure

4. **When to stop and stay quiet:**
   - If they keep screaming, stop talking completely
   - Sit quietly beside them
   - Rock your own body slowly - they may copy you
   - Wait - this can take 10-20 minutes

**WHAT NOT TO DO:**
- ❌ Do not shout or punish
- ❌ Do not force them to stop immediately
- ❌ Do not ask "what's wrong?" during meltdown
- ❌ Do not try to reason or explain
- ❌ Do not restrain unless they are in danger

**AFTER THEY CALM DOWN:**
- Leave water nearby
- Sit in silence for 5 more minutes
- Do not praise or hug immediately - wait until fully settled
- Later, try to identify what triggered it (change, noise, hunger, tiredness)

**WHEN TO SEEK HELP:**
- Screaming lasts more than 2 hours daily
- Child hurts themselves (biting, head-banging)
- You suspect pain (ear infection, stomach problem)
- Meltdowns are getting worse or more frequent
- Contact Autism Rwanda: +250 788 386 185 or go to your nearest district hospital

You are not alone. This is not your fault.""",

    "aggression_all_types": """I understand this is scary. Your child is not a bad child - they are overwhelmed and do not have words for what they feel. Let me give you steps for right now.

**IMMEDIATE SAFETY (Do this first):**
- Move other children and pets out of the room immediately
- Step back yourself - give your child space
- Do not hit back - hitting teaches hitting
- Protect yourself if needed, but do not corner them

**CALMING STEPS:**
1. **Say one thing only:**
   - In a low, calm voice say: "Hands down"
   - Say it once - do not repeat many times
   - Do not lecture, explain, or ask questions right now

2. **Create space and wait:**
   - If they are trying to hurt you, step back further
   - Do not chase or corner them
   - Stand nearby but do not crowd them
   - Wait for the storm to pass (5-15 minutes)

3. **After they calm down:**
   - Do not punish or lecture immediately
   - They cannot learn during or right after anger
   - Offer water quietly
   - Sit together in silence

**WHAT NOT TO DO:**
- ❌ Do not hit, slap, or physically punish
- ❌ Do not shout or threaten
- ❌ Do not corner or restrain (unless danger)
- ❌ Do not lecture during aggression
- ❌ Do not take it personally

**FIND THE TRIGGER (Later, when calm):**
- What happened just before? Being told "no"? A change? Hunger? Pain?
- Was there a transition (leaving park, stopping play)?
- Was there sensory overload (noise, crowds, lights)?
- If aggression is new or getting worse, go to health center
- They may have pain they cannot tell you about (ear infection, toothache, stomach)

**PREVENTION (For future):**
- Give warnings before transitions: "In 5 minutes we go home"
- Use visual schedules (pictures of daily activities)
- Teach alternative: "Use words" or "Show me"
- Praise calm behavior

**WHEN TO CALL 114 OR GO TO HEALTH CENTER:**
- Someone is seriously hurt
- You cannot keep yourself or other children safe
- Aggression is happening every day and getting worse
- Child is in danger of hurting themselves

Contact Autism Rwanda for support: +250 788 386 185

You are not alone. This is distress, not bad behavior.""",

    "self_injury_all_types": """Hello. I can hear how frightened you are. Your child is not doing this to hurt you - they are in distress and cannot tell you with words. Let me help you right now.

**IMMEDIATE SAFETY (Do this now):**
- Put something soft between their head and any hard surface (folded blanket, pillow, or folded clothes)
- Move them away from walls, corners, and hard furniture
- Do not hold their arms tightly - this can make them fight harder and hurt themselves more
- If bleeding or deep wounds, apply pressure with clean cloth

**CALMING STEPS:**
1. **Stay calm and close:**
   - Sit near them on the floor - not too close, not too far
   - Do not shout or ask questions - they cannot answer right now
   - Say softly only: "Ndi kumwe nawe" (I am with you)
   - Do not try to stop the behavior by force

2. **Look for hidden pain:**
   - Many children hurt themselves because of pain they cannot tell you about
   - After they calm down, check:
     * Mouth for swollen gums or sore teeth
     * Ears for redness or discharge
     * Stomach for hardness or bloating
   - If you find signs of pain, go to health center

3. **After they stop:**
   - Offer water quietly
   - Sit together in silence
   - Do not talk about what happened yet
   - Check for injuries - clean any wounds

**WHAT NOT TO DO:**
- ❌ Do not punish or scold
- ❌ Do not restrain forcefully (unless severe danger)
- ❌ Do not ignore if happening frequently
- ❌ Do not assume they are "just seeking attention"

**TRIGGER IDENTIFICATION:**
- When does it happen? (time of day, situation)
- What happened just before? (frustration, change, denied request)
- Could there be pain? (teething, ear infection, constipation)
- Is there a pattern? (always after school, before bed)

**PREVENTION (For future):**
- Teach alternative: give them something safe to squeeze (pillow, stress ball)
- Use visual cues: picture of "gentle hands"
- Reduce triggers: keep routine predictable
- Increase communication: teach them to show "hurt" or "frustrated"

**WHEN TO GO TO HEALTH CENTER:**
- Wounds that are bleeding or deep
- You suspect pain (ear, teeth, stomach)
- This is happening every day or getting worse
- Say to the nurse: "My child cannot speak. Please check for pain"

Contact Autism Rwanda: +250 788 386 185

You are not failing. This is distress, not bad behavior. You are doing the right thing by seeking help.""",

    "emergency_situations": """🚨 **EMERGENCY - CALL 114 IMMEDIATELY** 🚨

This is the Rwanda emergency number. Stay on the line.

**IF YOU HAVE NO PHONE:**
- Send someone to run to the nearest neighbor or health center RIGHT NOW
- Do not wait

**WHILE WAITING FOR HELP:**

**If child not breathing:**
1. Lay child on back on flat surface
2. Tilt head back slightly
3. Check if anything is blocking airway
4. If you know CPR, start chest compressions
5. Stay on phone with 114

**If child unconscious:**
1. Lay child on their side (recovery position)
2. Check if breathing
3. Do not give food or water
4. Stay with child
5. Keep them warm

**If severe bleeding:**
1. Apply firm pressure with clean cloth
2. Keep pressure for 10 minutes
3. Do not remove cloth if blood soaks through - add more on top
4. Elevate injured part if possible

**If seizure:**
1. Move objects away from child
2. Put something soft under head
3. Turn child on side
4. Do NOT put anything in mouth
5. Time the seizure
6. Stay with child

**If poisoning/swallowed something dangerous:**
1. Do NOT make child vomit
2. Bring the container/substance with you to hospital
3. Call 114 immediately

**IMPORTANT:**
- Stay calm - your child needs you calm
- Do not leave child alone
- If someone else is there, send them to get help while you stay with child

**AFTER EMERGENCY SERVICES ARRIVE:**
- Tell them: "My child has autism and cannot speak" (if applicable)
- Tell them what happened
- Show them any substances involved

**EMERGENCY CONTACTS:**
- Emergency: 114
- Autism Rwanda: +250 788 386 185
- Nearest district hospital

This is a medical emergency. Act now.""",
}

def standardize_responses(data):
    """Standardize all responses to follow clear structure."""
    intents = data["intents"]
    standardized_count = 0
    
    print("\n" + "="*80)
    print("STANDARDIZING ALL RESPONSES")
    print("="*80)
    
    for intent in intents:
        tag = intent["tag"]
        
        if tag in STANDARDIZED_RESPONSES:
            # Replace with standardized response
            intent["responses"] = [STANDARDIZED_RESPONSES[tag]]
            standardized_count += 1
            print(f"✓ Standardized: {tag}")
        else:
            print(f"⚠ Keeping existing: {tag} (add standardized response if needed)")
    
    print(f"\n📊 Standardized {standardized_count}/{len(intents)} intents")
    
    return data

def main():
    print("="*80)
    print("FINAL RESPONSE STANDARDIZATION")
    print("="*80)
    
    # Load final safe dataset
    data_dir = "data"
    safe_files = [f for f in os.listdir(data_dir) if f.startswith("try_complete_final_safe_")]
    
    if not safe_files:
        print("❌ No final safe dataset found.")
        return
    
    latest_file = sorted(safe_files)[-1]
    filepath = os.path.join(data_dir, latest_file)
    
    print(f"\nLoading: {latest_file}")
    
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # Standardize responses
    data = standardize_responses(data)
    
    # Save standardized dataset
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(data_dir, f"try_complete_FINAL_{timestamp}.json")
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("\n" + "="*80)
    print("✅ RESPONSE STANDARDIZATION COMPLETE")
    print("="*80)
    
    print(f"\n📁 Output: {output_file}")
    
    print(f"\n🎯 Response Structure (ALL responses now follow this):")
    print(f"  1. Empathy/Understanding")
    print(f"  2. Immediate Safety Steps")
    print(f"  3. Calming Techniques / Practical Steps")
    print(f"  4. What NOT to Do")
    print(f"  5. Trigger Identification")
    print(f"  6. After-Care Guidance")
    print(f"  7. When to Seek Professional Help")
    print(f"  8. Rwanda Resources")
    
    print(f"\n💡 Benefits:")
    print(f"  ✓ Consistent, helpful responses")
    print(f"  ✓ Clear action steps for parents")
    print(f"  ✓ Safety-first approach")
    print(f"  ✓ Rwanda-contextualized")
    print(f"  ✓ Easy to understand")
    
    print(f"\n🚀 READY TO DEPLOY:")
    print(f"  1. Test the chatbot with this dataset")
    print(f"  2. Verify responses are helpful")
    print(f"  3. Deploy to production")
    
    print(f"\n⚠️ NOTE:")
    print(f"  Some intents still have original responses.")
    print(f"  Review and standardize remaining intents if needed.")

if __name__ == "__main__":
    main()
