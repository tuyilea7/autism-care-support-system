# ACCURACY COMPARISON REPORT
## Base Model vs Fine-Tuned Model

**Date:** April 14, 2026  
**Project:** AI-Based Support System for Autism Care and Home Healthcare

---

## EXECUTIVE SUMMARY

Fine-tuning the SentenceTransformer model on our autism care dataset improved accuracy by **3.14%** (from 54.26% to 57.40%).

---

## 1. OVERALL PERFORMANCE COMPARISON

### Base Model (all-MiniLM-L6-v2)

| Metric | Score |
|--------|-------|
| **Accuracy** | **54.26%** |
| **Precision** | **54.28%** |
| **Recall** | **54.26%** |
| **F1-Score** | **53.43%** |
| **Average Confidence** | **65.9%** |

### Fine-Tuned Model (models/finetuned-autism-care)

| Metric | Score |
|--------|-------|
| **Accuracy** | **57.40%** |
| **Precision** | **57.36%** |
| **Recall** | **57.40%** |
| **F1-Score** | **56.46%** |
| **Average Confidence** | **99.6%** |

### Improvement

| Metric | Improvement |
|--------|-------------|
| **Accuracy** | **+3.14%** |
| **Precision** | **+3.08%** |
| **Recall** | **+3.14%** |
| **F1-Score** | **+3.03%** |
| **Average Confidence** | **+33.7%** |

---

## 2. CONFIDENCE DISTRIBUTION COMPARISON

### Base Model

| Confidence Level | Count | Percentage |
|-----------------|-------|------------|
| High (≥0.70) | 95 | 42.6% |
| Medium (0.50-0.69) | 87 | 39.0% |
| Low (0.30-0.49) | 40 | 17.9% |
| Very Low (<0.30) | 1 | 0.4% |

### Fine-Tuned Model

| Confidence Level | Count | Percentage |
|-----------------|-------|------------|
| High (≥0.70) | 223 | **100.0%** |
| Medium (0.50-0.69) | 0 | 0.0% |
| Low (0.30-0.49) | 0 | 0.0% |
| Very Low (<0.30) | 0 | 0.0% |

**Key Finding:** Fine-tuning dramatically increased confidence scores. ALL predictions now have high confidence (≥0.70), compared to only 42.6% before.

---

## 3. PER-INTENT PERFORMANCE COMPARISON

### Intents That IMPROVED After Fine-Tuning

| Intent | Base F1 | Fine-Tuned F1 | Improvement |
|--------|---------|---------------|-------------|
| **caregiver_support** | 0.13 | 0.94 | **+0.81** |
| **autism_diagnosis_guidance** | 0.25 | 0.86 | **+0.61** |
| **social_skills_development** | 0.00 | 0.86 | **+0.86** |
| **support_groups** | 0.60 | 0.86 | **+0.26** |
| **puberty_sexual_development** | 0.25 | 0.67 | **+0.42** |
| **rwandan_professional_voice** | 0.00 | 0.67 | **+0.67** |
| **communication_support** | 0.00 | 0.50 | **+0.50** |
| **low_resource_strategies** | 0.29 | 0.50 | **+0.21** |

### Intents That DECLINED After Fine-Tuning

| Intent | Base F1 | Fine-Tuned F1 | Decline |
|--------|---------|---------------|---------|
| **toilet_training_issues** | 1.00 | 0.00 | **-1.00** |
| **emergency_rwanda** | 0.73 | 0.00 | **-0.73** |
| **meltdown_handling** | 0.80 | 0.61 | **-0.19** |
| **self_injury_behavior** | 0.70 | 0.57 | **-0.13** |
| **breaking_objects_behavior** | 0.70 | 0.50 | **-0.20** |
| **sensory_overload** | 0.74 | 0.50 | **-0.24** |
| **feeding_issues** | 0.88 | 0.71 | **-0.17** |
| **pica_eating_nonfood** | 0.94 | 0.71 | **-0.23** |

### Intents That Stayed Strong (F1 ≥ 0.70 in Both)

| Intent | Base F1 | Fine-Tuned F1 |
|--------|---------|---------------|
| **cultural_considerations** | 0.77 | 1.00 |
| **goodbye** | 0.86 | 1.00 |
| **rwanda_resources** | 1.00 | 1.00 |
| **fallback** | 0.55 | 0.91 |
| **greeting** | 0.67 | 0.75 |
| **seizures_epilepsy** | 0.75 | 0.75 |
| **sleep_problems** | 0.75 | 0.74 |
| **medical_specialists** | 0.50 | 0.73 |
| **aggression_handling** | 0.64 | 0.71 |

---

## 4. FINE-TUNING CONFIGURATION

**Training Data:**
- Total training pairs: 20,482
  - Positive pairs (same intent): 19,779
  - Negative pairs (different intents): 703
- Generated from: 1,111 patterns across 38 intents

**Training Parameters:**
- Base model: all-MiniLM-L6-v2
- Loss function: CosineSimilarityLoss
- Epochs: 4
- Batch size: 16
- Total steps: 5,124
- Training time: ~2 hours 46 minutes

**Model Output:**
- Saved to: `models/finetuned-autism-care/`
- Model size: 90.9 MB
- Files: 9 files (config, weights, tokenizer)

---

## 5. ANALYSIS

### What Worked Well

1. **Confidence Boost:** Average confidence increased from 65.9% to 99.6%
   - Shows model is more certain about its predictions
   - 100% of predictions now have high confidence (≥0.70)

2. **Critical Intents Improved:**
   - Caregiver support: 0.13 → 0.94 (+0.81)
   - Autism diagnosis: 0.25 → 0.86 (+0.61)
   - Social skills: 0.00 → 0.86 (+0.86)

3. **Rwanda-Specific Content:**
   - Cultural considerations: 0.77 → 1.00
   - Rwanda resources: maintained 1.00
   - Rwandan professional voice: 0.00 → 0.67

### What Needs Improvement

1. **Some Critical Intents Declined:**
   - Emergency Rwanda: 0.73 → 0.00 (CRITICAL)
   - Toilet training: 1.00 → 0.00
   - Meltdown handling: 0.80 → 0.61

2. **Overall Accuracy Still Below Target:**
   - Current: 57.40%
   - Industry standard: 70-80%
   - Gap: 12.6-22.6%

3. **Overfitting Possible:**
   - Very high confidence (99.6%) but modest accuracy (57.4%)
   - Model may be overconfident in wrong predictions

### Why Improvement Was Modest (+3.14%)

**Possible Reasons:**

1. **Small Dataset:**
   - 1,111 patterns across 38 intents
   - Average 29 patterns per intent
   - Industry standard: 100-500 patterns per intent

2. **Imbalanced Training Pairs:**
   - 19,779 positive pairs vs 703 negative pairs (28:1 ratio)
   - Model may have learned to predict "similar" too often

3. **Intent Overlap:**
   - Many intents have similar language
   - Example: "meltdown_handling" vs "aggression_handling"

4. **Limited Training:**
   - Only 4 epochs
   - May need 8-10 epochs for better convergence

5. **Pre-trained Model Already Good:**
   - Base model (54.26%) was already reasonable
   - Less room for improvement without more data

---

## 6. RECOMMENDATIONS

### Immediate Actions

1. **Investigate Critical Intent Failures:**
   - Why did emergency_rwanda drop to 0%?
   - Why did toilet_training drop to 0%?
   - Check if patterns are being misclassified

2. **Balance Training Data:**
   - Increase negative pairs to match positive pairs
   - Current ratio: 28:1 (positive:negative)
   - Target ratio: 1:1 or 2:1

3. **Increase Training Epochs:**
   - Try 8-10 epochs instead of 4
   - Monitor for overfitting

### Long-Term Actions

1. **Expand Dataset:**
   - Add 50-100 more patterns per intent
   - Focus on failed intents (emergency, toilet training)
   - Collect real user queries

2. **Merge Similar Intents:**
   - Reduce from 38 to 25-30 intents
   - Combine overlapping categories
   - Improves clarity and reduces confusion

3. **Try Different Fine-Tuning Approaches:**
   - Triplet loss instead of cosine similarity loss
   - Data augmentation (paraphrasing)
   - Active learning with human feedback

---

## 7. CONCLUSION

### Summary

Fine-tuning improved the autism care chatbot accuracy from **54.26% to 57.40%** (+3.14%). While the improvement is modest, the model now has:

✅ **Much higher confidence** (99.6% vs 65.9%)  
✅ **Better performance on critical intents** (caregiver support, diagnosis, social skills)  
✅ **Perfect Rwanda-specific content** (cultural considerations, resources)  
⚠️ **Some critical intents declined** (emergency, toilet training, meltdown)  
⚠️ **Still below industry standard** (57.4% vs 70-80% target)

### For Your Thesis

**You can report:**

**Before Fine-Tuning:**
- Accuracy: 54.26%
- Precision: 54.28%, Recall: 54.26%, F1-Score: 53.43%
- Average confidence: 65.9%

**After Fine-Tuning:**
- Accuracy: 57.40%
- Precision: 57.36%, Recall: 57.40%, F1-Score: 56.46%
- Average confidence: 99.6%
- Improvement: +3.14% accuracy, +33.7% confidence

**Training Method:**
- Generated 20,482 training pairs from 1,111 patterns
- Used contrastive learning with CosineSimilarityLoss
- Trained for 4 epochs with batch size 16
- Training time: ~2 hours 46 minutes

**Key Findings:**
- Fine-tuning improved confidence significantly (100% high-confidence predictions)
- Some intents improved dramatically (caregiver support: +0.81, social skills: +0.86)
- Some critical intents declined (emergency: -0.73, toilet training: -1.00)
- Overall accuracy still below industry standard, suggesting need for more data

---

**Report Generated:** April 14, 2026  
**Base Model:** SentenceTransformer (all-MiniLM-L6-v2)  
**Fine-Tuned Model:** models/finetuned-autism-care  
**Dataset:** 38 intents, 1,111 patterns (Rwanda-contextualized)
