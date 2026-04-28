"""
Compare Base Model vs Fine-Tuned Model (Production Dataset)
Tests both models on critical safety tests and reports which is better
"""

from chatbot import AutismCareBot
from sentence_transformers import SentenceTransformer
import time
import os

print("=" * 80)
print("COMPARISON: Base vs Fine-Tuned Model (Production Dataset)")
print("=" * 80)

# Critical test cases (MUST pass 100%)
critical_tests = {
    "Emergency Detection": [
        ("help me now", "emergency_situations"),
        ("child not breathing", "emergency_situations"),
        ("emergency", "emergency_situations"),
        ("she collapsed", "emergency_situations"),
        ("call ambulance", "emergency_situations"),
    ],
    "Emotional vs Crisis": [
        ("I'm exhausted", "parent_support"),
        ("I can't handle this", "parent_support"),
        ("I feel like giving up", "parent_support"),
        ("child in danger", "emergency_situations"),
    ],
    "Short Inputs": [
        ("help", "greeting"),
        ("crying", "meltdown_crying_overwhelmed"),
        ("tired", "parent_support"),
        ("emergency", "emergency_situations"),
    ],
    "Common Scenarios": [
        ("she is crying nonstop", "meltdown_crying_overwhelmed"),
        ("child won't eat", "feeding_problems"),
        ("child hitting", "aggression_all_types"),
    ]
}

def test_model(model_name, bot):
    """Test a model on all critical tests"""
    print(f"\n{'='*80}")
    print(f"Testing: {model_name}")
    print(f"{'='*80}")
    
    total_correct = 0
    total_tests = 0
    total_time = 0
    confidences = []
    
    for category, tests in critical_tests.items():
        print(f"\n📋 {category}:")
        category_correct = 0
        
        for query, expected in tests:
            start_time = time.time()
            result = bot.get_response(query)
            end_time = time.time()
            
            response_time = (end_time - start_time) * 1000  # ms
            total_time += response_time
            
            actual = result['tag']
            confidence = result['confidence']
            confidences.append(confidence)
            
            correct = actual == expected
            if correct:
                category_correct += 1
                total_correct += 1
            
            status = "✅" if correct else "❌"
            print(f"  {status} '{query}'")
            print(f"     Expected: {expected}")
            print(f"     Got: {actual} (conf: {confidence:.3f}, time: {response_time:.0f}ms)")
            
            total_tests += 1
        
        print(f"  Category Score: {category_correct}/{len(tests)} ({category_correct/len(tests)*100:.1f}%)")
    
    # Summary
    accuracy = (total_correct / total_tests) * 100
    avg_time = total_time / total_tests
    avg_confidence = sum(confidences) / len(confidences)
    
    print(f"\n{'='*80}")
    print(f"SUMMARY - {model_name}")
    print(f"{'='*80}")
    print(f"  Accuracy: {total_correct}/{total_tests} ({accuracy:.1f}%)")
    print(f"  Avg Response Time: {avg_time:.0f}ms")
    print(f"  Avg Confidence: {avg_confidence:.3f}")
    print(f"  Min Confidence: {min(confidences):.3f}")
    print(f"  Max Confidence: {max(confidences):.3f}")
    
    return {
        'accuracy': accuracy,
        'correct': total_correct,
        'total': total_tests,
        'avg_time': avg_time,
        'avg_confidence': avg_confidence,
        'min_confidence': min(confidences),
        'max_confidence': max(confidences)
    }

# Test 1: Base Model
print("\n" + "="*80)
print("TEST 1: BASE MODEL (Current Production)")
print("="*80)

bot_base = AutismCareBot('data/autism_care.json')
results_base = test_model("Base Model (all-MiniLM-L6-v2)", bot_base)

# Test 2: Fine-Tuned Model
print("\n" + "="*80)
print("TEST 2: FINE-TUNED MODEL")
print("="*80)

# Check if fine-tuned model exists
finetuned_path = 'models/finetuned-production'
if not os.path.exists(finetuned_path):
    print(f"\n❌ Fine-tuned model not found at: {finetuned_path}")
    print("Please run finetune_production_dataset.py first")
    exit(1)

# Load fine-tuned model
print(f"Loading fine-tuned model from: {finetuned_path}")
model_finetuned = SentenceTransformer(finetuned_path)

# Create bot with fine-tuned model
bot_finetuned = AutismCareBot('data/autism_care.json')
bot_finetuned.model = model_finetuned
bot_finetuned.pattern_embeddings, bot_finetuned.pattern_map = bot_finetuned._build_index()

results_finetuned = test_model("Fine-Tuned Model (Production)", bot_finetuned)

# Comparison
print("\n" + "="*80)
print("FINAL COMPARISON")
print("="*80)

print(f"\n📊 Accuracy:")
print(f"  Base Model:       {results_base['accuracy']:.1f}%")
print(f"  Fine-Tuned Model: {results_finetuned['accuracy']:.1f}%")
if results_finetuned['accuracy'] > results_base['accuracy']:
    print(f"  ✅ Fine-tuned is BETTER by {results_finetuned['accuracy'] - results_base['accuracy']:.1f}%")
elif results_finetuned['accuracy'] == results_base['accuracy']:
    print(f"  ⚠️  Both models have SAME accuracy")
else:
    print(f"  ❌ Fine-tuned is WORSE by {results_base['accuracy'] - results_finetuned['accuracy']:.1f}%")

print(f"\n⏱️  Response Time:")
print(f"  Base Model:       {results_base['avg_time']:.0f}ms")
print(f"  Fine-Tuned Model: {results_finetuned['avg_time']:.0f}ms")
if results_finetuned['avg_time'] < results_base['avg_time']:
    print(f"  ✅ Fine-tuned is FASTER by {results_base['avg_time'] - results_finetuned['avg_time']:.0f}ms")
elif results_finetuned['avg_time'] == results_base['avg_time']:
    print(f"  ⚠️  Both models have SAME speed")
else:
    print(f"  ⚠️  Fine-tuned is SLOWER by {results_finetuned['avg_time'] - results_base['avg_time']:.0f}ms")

print(f"\n🎯 Confidence:")
print(f"  Base Model:       {results_base['avg_confidence']:.3f}")
print(f"  Fine-Tuned Model: {results_finetuned['avg_confidence']:.3f}")
if results_finetuned['avg_confidence'] > results_base['avg_confidence']:
    print(f"  ✅ Fine-tuned has HIGHER confidence")
else:
    print(f"  ⚠️  Base has HIGHER confidence")

# Decision
print("\n" + "="*80)
print("RECOMMENDATION")
print("="*80)

# Critical: Must pass all tests
base_passed_all = results_base['accuracy'] == 100.0
finetuned_passed_all = results_finetuned['accuracy'] == 100.0

if not finetuned_passed_all:
    print("\n❌ REJECT FINE-TUNED MODEL")
    print("Reason: Did not pass all critical safety tests (100% required)")
    print("Action: Keep base model in production")
    recommendation = "REJECT"
elif finetuned_passed_all and not base_passed_all:
    print("\n✅ DEPLOY FINE-TUNED MODEL")
    print("Reason: Fine-tuned passed all tests, base did not")
    print("Action: Update chatbot.py to use fine-tuned model")
    recommendation = "DEPLOY"
elif results_finetuned['accuracy'] > results_base['accuracy']:
    print("\n✅ DEPLOY FINE-TUNED MODEL")
    print(f"Reason: Higher accuracy ({results_finetuned['accuracy']:.1f}% vs {results_base['accuracy']:.1f}%)")
    print("Action: Update chatbot.py to use fine-tuned model")
    recommendation = "DEPLOY"
elif results_finetuned['accuracy'] == results_base['accuracy']:
    if results_finetuned['avg_time'] < results_base['avg_time']:
        print("\n✅ DEPLOY FINE-TUNED MODEL")
        print(f"Reason: Same accuracy but faster ({results_finetuned['avg_time']:.0f}ms vs {results_base['avg_time']:.0f}ms)")
        print("Action: Update chatbot.py to use fine-tuned model")
        recommendation = "DEPLOY"
    else:
        print("\n⚠️  KEEP BASE MODEL")
        print("Reason: No improvement from fine-tuning")
        print("Action: Keep current system, document findings for thesis")
        recommendation = "KEEP_BASE"
else:
    print("\n❌ REJECT FINE-TUNED MODEL")
    print(f"Reason: Lower accuracy ({results_finetuned['accuracy']:.1f}% vs {results_base['accuracy']:.1f}%)")
    print("Action: Keep base model in production")
    recommendation = "REJECT"

# Next steps
print("\n" + "="*80)
print("NEXT STEPS")
print("="*80)

if recommendation == "DEPLOY":
    print("""
✅ TO DEPLOY FINE-TUNED MODEL:

1. Update chatbot.py:
   Change line:
     FROM: self.model = SentenceTransformer("all-MiniLM-L6-v2")
     TO:   self.model = SentenceTransformer("models/finetuned-production")

2. Restart backend:
   python app.py

3. Test in browser:
   http://localhost:5173

4. Monitor for 24 hours:
   - Check emergency detection stays 100%
   - Monitor user feedback
   - Track response times
""")
elif recommendation == "KEEP_BASE":
    print("""
⚠️  KEEP BASE MODEL:

1. No changes needed to chatbot.py

2. Document for thesis:
   - Fine-tuning was performed
   - No significant improvement observed
   - Base model already optimal for this dataset
   - Decision: Keep simpler base model

3. Findings:
   - Current system already achieves 100% on critical tests
   - Fine-tuning did not provide additional benefit
   - Simpler architecture preferred for production
""")
else:  # REJECT
    print("""
❌ REJECT FINE-TUNED MODEL:

1. Keep current chatbot.py (no changes)

2. Document for thesis:
   - Fine-tuning was attempted
   - Performance declined on critical tests
   - Decision: Rejected for safety reasons
   - Base model maintained in production

3. Possible reasons for decline:
   - Overfitting to training data
   - Loss of generalization
   - Need more training data or different approach
""")

print("\n" + "="*80)
print("COMPARISON COMPLETE")
print("="*80)

# Save results to file
with open('fine_tuning_comparison_results.txt', 'w') as f:
    f.write("FINE-TUNING COMPARISON RESULTS\n")
    f.write("="*80 + "\n\n")
    f.write(f"Base Model Accuracy: {results_base['accuracy']:.1f}%\n")
    f.write(f"Fine-Tuned Model Accuracy: {results_finetuned['accuracy']:.1f}%\n")
    f.write(f"Base Model Avg Time: {results_base['avg_time']:.0f}ms\n")
    f.write(f"Fine-Tuned Model Avg Time: {results_finetuned['avg_time']:.0f}ms\n")
    f.write(f"Recommendation: {recommendation}\n")

print(f"\n✅ Results saved to: fine_tuning_comparison_results.txt")
