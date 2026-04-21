# Accuracy Improvement Roadmap
## From 57% to 75% Accuracy

**Current Status:** 56.69% (base model with 1,420 patterns)  
**Target:** 75%  
**Gap:** 18.31%

---

## What We've Done So Far

### ✅ Step 1: Dataset Balancing (COMPLETED)
- Added 261 new patterns using paraphrasing
- Dataset: 1,159 → 1,420 patterns (+22.5%)
- Used multiple "voices" (direct, descriptive, emotional, Kinyarwanda-English mix)
- Result: Precision improved 58.42% → 60.04%

**Impact:** +1.62% precision improvement, better balance across intents

---

## Next Steps to Reach 75%

### Step 2: Re-train Fine-Tuned Model (HIGH IMPACT)
**What:** Fine-tune with the new balanced dataset (1,420 patterns)  
**Expected:** 56.69% → 62-65% (+5-8%)  
**Time:** 3 hours training  
**Action:** Run `python finetune_model.py`

### Step 3: Resolve Semantic Overlap (MEDIUM IMPACT)
**Problem:** AI confuses similar intents  
**Examples:**
- "Screaming" appears in: meltdown_handling, sensory_overload, aggression
- "Crying" appears in: meltdown_handling, communication_support, caregiver_support

**Solution:** Make patterns more unique by focusing on:
- **Meltdown**: Loss of control, overwhelm
- **Sensory**: Specific triggers (noise, lights, touch)
- **Aggression**: Hitting, biting, hurting others

**Expected:** +3-5% accuracy  
**Time:** 2 hours to review and adjust patterns

### Step 4: Add More Patterns (HIGH IMPACT)
**Current:** 1,420 patterns (37.4 per intent)  
**Target:** 1,800-2,000 patterns (50 per intent)  
**Need:** +380-580 more patterns

**Focus on weakest intents:**
1. adult_services (F1: 0.14) - add 20 patterns
2. transition_planning (F1: 0.14) - add 20 patterns
3. financial_legal_planning (F1: 0.18) - add 20 patterns
4. medical_specialists (F1: 0.22) - add 20 patterns
5. caregiver_support (F1: 0.22) - add 20 patterns

**Expected:** +5-8% accuracy  
**Time:** 3-4 hours

### Step 5: Implement Confidence Threshold (USER SATISFACTION)
**What:** Set minimum confidence threshold (e.g., 0.60)  
**Logic:** If confidence < 60%, return fallback response  
**Impact:** Won't increase ML accuracy number, but improves user experience  
**Time:** 15 minutes to implement

---

## Realistic Timeline

| Step | Action | Time | Expected Accuracy | Cumulative |
|------|--------|------|-------------------|------------|
| **Current** | Balanced dataset | - | 56.69% | 56.69% |
| **Step 2** | Re-train fine-tuned model | 3h | +5-8% | 62-65% |
| **Step 3** | Resolve semantic overlap | 2h | +3-5% | 65-70% |
| **Step 4** | Add 400 more patterns | 4h | +5-8% | 70-75% |
| **Step 5** | Confidence threshold | 15min | User satisfaction | 70-75% |

**Total Time:** ~9-10 hours  
**Expected Final Accuracy:** 70-75%

---

## Priority Actions (Do These First)

### 1. Re-train Fine-Tuned Model (NOW)
```bash
cd autism-care-system/backend
python finetune_model.py
```
**Why:** Biggest immediate impact with existing data  
**Expected:** 56.69% → 62-65%

### 2. Test Fine-Tuned Model
```bash
python test_accuracy_finetuned.py
```
**Why:** Verify improvement

### 3. If Still Below 70%, Add More Patterns
Focus on these 10 weakest intents:
1. adult_services
2. transition_planning
3. financial_legal_planning
4. medical_specialists
5. caregiver_support
6. professional_referral
7. autism_diagnosis_guidance
8. rwandan_context
9. social_skills_development
10. therapy_services

---

## Current Dataset Statistics

| Metric | Value |
|--------|-------|
| **Total Intents** | 38 |
| **Total Patterns** | 1,420 |
| **Avg Patterns/Intent** | 37.4 |
| **Balanced Intents (≥30)** | 32 |
| **Weak Intents (<30)** | 6 |
| **Base Model Accuracy** | 56.69% |
| **Fine-Tuned Model Accuracy** | 57.40% (old dataset) |

---

## Top Performing Intents (F1 ≥ 0.70)

| Intent | F1-Score | Status |
|--------|----------|--------|
| goodbye | 1.00 | ✅ Perfect |
| sleep_problems | 0.90 | ✅ Excellent |
| fallback | 0.83 | ✅ Good |
| rwanda_resources | 0.80 | ✅ Good |
| breaking_objects_behavior | 0.80 | ✅ Good |
| seizures_epilepsy | 0.80 | ✅ Good |
| greeting | 0.77 | ✅ Good |
| support_groups | 0.77 | ✅ Good |
| meltdown_handling | 0.73 | ✅ Good |
| toilet_training_issues | 0.73 | ✅ Good |
| elopement_wandering | 0.71 | ✅ Good |
| emergency_rwanda | 0.71 | ✅ Good |
| feeding_issues | 0.70 | ✅ Good |

---

## Weakest Intents (F1 < 0.40) - NEED ATTENTION

| Intent | F1-Score | Issue | Action Needed |
|--------|----------|-------|---------------|
| adult_services | 0.14 | Too few patterns | Add 20 patterns |
| transition_planning | 0.14 | Too few patterns | Add 20 patterns |
| financial_legal_planning | 0.18 | Too few patterns | Add 20 patterns |
| caregiver_support | 0.22 | Semantic overlap | Make patterns more unique |
| medical_specialists | 0.22 | Too few patterns | Add 20 patterns |
| rwandan_context | 0.31 | Semantic overlap | Merge with rwanda_resources? |
| social_skills_development | 0.33 | Too few patterns | Add 20 patterns |
| autism_diagnosis_guidance | 0.36 | Semantic overlap | Make patterns more specific |
| professional_referral | 0.38 | Overlaps with medical_specialists | Merge or differentiate |

---

## Supervisor's Recommendations (Implemented)

✅ **Step 1: Balance Your Intents** - DONE (added 261 patterns)  
⏳ **Step 2: Use Paraphrasing** - DONE (used multiple voices)  
⏳ **Step 3: Resolve Semantic Overlap** - TODO (next priority)  
⏳ **Step 4: Fine-Tune Temperature/Thresholds** - TODO (after re-training)  
⏳ **Step 5: Expand Dataset** - IN PROGRESS (1,420/2,000 patterns)

---

## Recommendation

**Do this NOW to get to 65%:**
1. Re-train fine-tuned model with 1,420 patterns (3 hours)
2. Test accuracy (should reach 62-65%)

**Then do this to get to 70-75%:**
3. Add 20 patterns to each of the 10 weakest intents (4 hours)
4. Resolve semantic overlap (2 hours)
5. Re-train again (3 hours)

**Total time to 70-75%:** ~12 hours of work

---

**Last Updated:** April 20, 2026  
**Current Accuracy:** 56.69% (base), 57.40% (fine-tuned with old dataset)  
**Next Action:** Re-train fine-tuned model with 1,420 patterns
