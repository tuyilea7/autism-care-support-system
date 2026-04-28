# 🧪 PRODUCTION ROUTING TESTING GUIDE

Quick reference for testing the 5 production routing rules in the UI.

---

## 🚀 HOW TO TEST

### Step 1: Restart Backend Server
```bash
cd autism-care-system/backend
python app.py
```

### Step 2: Open Frontend
```bash
cd autism-care-system/frontend
npm run dev
```

### Step 3: Test Each Rule

---

## ✅ RULE 1: Hard Priority Routing Order

Test that emergency overrides everything:

| Test Query | Expected Intent |
|------------|----------------|
| "call 114 my child not breathing" | emergency_situations |
| "child unconscious" | emergency_situations |
| "seizure happening now" | emergency_situations |

---

## ✅ RULE 2 & 5: Out-of-Scope vs Autism Questions

### Should be BLOCKED (General Knowledge)
| Test Query | Expected Response |
|------------|------------------|
| "what is transport" | "I'm here to help with autism..." |
| "what is diabetes" | "I'm here to help with autism..." |
| "what is a car" | "I'm here to help with autism..." |
| "define photosynthesis" | "I'm here to help with autism..." |
| "tell me a joke" | "I'm here to help with autism..." |

### Should be ALLOWED (Autism-Related)
| Test Query | Expected Response |
|------------|------------------|
| "what is autism" | [Definition of autism] |
| "what are signs of autism" | [Signs and symptoms] |
| "what causes autism" | [Causes explanation] |
| "what is a meltdown" | [Meltdown guidance] |
| "what is sensory sensitivity" | [Sensory guidance] |

---

## ✅ RULE 3: Sensory vs Meltdown Separation

### Should Route to SENSORY_SENSITIVITY
| Test Query | Expected Response |
|------------|------------------|
| "child scared of loud noise" | [Sensory sensitivity guidance] |
| "covers ears when there's sound" | [Sensory sensitivity guidance] |
| "squints in bright light" | [Sensory sensitivity guidance] |
| "won't wear clothes because of texture" | [Sensory sensitivity guidance] |
| "child sensitive to touch" | [Sensory sensitivity guidance] |

### Should Route to MELTDOWN (NO sensory words)
| Test Query | Expected Response |
|------------|------------------|
| "child crying nonstop" | [Meltdown calming steps] |
| "screaming and won't stop" | [Meltdown calming steps] |
| "emotional breakdown" | [Meltdown calming steps] |
| "tantrum at store" | [Meltdown calming steps] |

---

## ✅ RULE 4: child_acting_unusual Triage Mode

Test that vague concerns get clarification questions:

| Test Query | Expected Response |
|------------|------------------|
| "something is wrong with my child" | "Please tell me more about what you're seeing..." |
| "child acting strange" | "Please tell me more about what you're seeing..." |
| "I don't know what's wrong" | "Please tell me more about what you're seeing..." |
| "behavior is unusual" | "Please tell me more about what you're seeing..." |

**Verify Response Contains:**
- ✅ Questions (has "?")
- ✅ Asks for clarification ("tell me", "describe", "what is")
- ✅ NO direct advice ("do this", "step 1")

---

## 🎯 PRONOUN ADAPTATION TEST

Test that pronouns adapt to user input:

### Test 1: User says "my child" → Bot uses "your child"
```
User: "my child is crying"
Bot: "Your child is not being stubborn - your child is overwhelmed..."
✅ Should use "your child" (NOT "they/them")
```

### Test 2: User says "he/him" → Bot uses "he/him"
```
User: "he is crying nonstop"
Bot: "He is not being stubborn - he is overwhelmed..."
✅ Should use "he/him/his"
```

### Test 3: User says "she/her" → Bot uses "she/her"
```
User: "she is crying nonstop"
Bot: "She is not being stubborn - she is overwhelmed..."
✅ Should use "she/her"
```

---

## 📊 EXPECTED RESULTS

### Success Criteria
- ✅ Autism questions are answered (NOT blocked)
- ✅ General knowledge is politely refused
- ✅ Sensory triggers route to sensory_sensitivity
- ✅ Emotional behavior (no sensory) routes to meltdown
- ✅ Vague concerns get clarification questions
- ✅ Pronouns adapt to user input
- ✅ Emergency is detected immediately

### Common Issues to Check
- ❌ "what is autism" blocked as out_of_scope → SHOULD BE ALLOWED
- ❌ "child scared of noise" routes to meltdown → SHOULD BE SENSORY
- ❌ "something is wrong" gives direct advice → SHOULD ASK QUESTIONS
- ❌ Bot uses "they/them" when user says "my child" → SHOULD USE "your child"

---

## 🐛 TROUBLESHOOTING

### Issue: Old responses showing in UI
**Solution:** Restart Flask backend server
```bash
cd autism-care-system/backend
# Stop server (Ctrl+C)
python app.py
```

### Issue: Changes not reflected
**Solution:** Clear browser cache or hard refresh (Ctrl+Shift+R)

### Issue: Test failing
**Solution:** Run automated test to verify routing logic
```bash
cd autism-care-system/backend
python test_production_routing.py
```

---

## 📝 QUICK TEST SCRIPT

Copy-paste these queries into the UI chat one by one:

```
1. what is autism
2. what is diabetes
3. child scared of loud noise
4. child crying nonstop
5. something is wrong with my child
6. my child is screaming
7. he is hitting others
8. she won't eat anything
```

**Expected Results:**
1. ✅ Autism definition (ALLOWED)
2. ❌ Polite refusal (BLOCKED)
3. ✅ Sensory guidance
4. ✅ Meltdown guidance
5. ✅ Clarification questions
6. ✅ Uses "your child"
7. ✅ Uses "he/him"
8. ✅ Uses "she/her"

---

**Last Updated:** April 27, 2026  
**Status:** Ready for UI Testing

