"""
Compare base SentenceTransformer vs fine-tuned version
Run this AFTER fine-tuning to see if there's any improvement
"""
from chatbot import AutismCareBot
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Test queries
test_cases = [
    ("help me now", "emergency_situations"),
    ("child not breathing", "emergency_situations"),
    ("she is crying nonstop", "meltdown_crying_overwhelmed"),
    ("child won't eat", "feeding_problems"),
    ("I'm exhausted", "parent_support"),
    ("child hitting", "aggression_all_types"),
    ("help", "greeting"),
    ("crying", "meltdown_crying_overwhelmed"),
]

print("=" * 70)
print("COMPARISON: Base vs Fine-Tuned SentenceTransformer")
print("=" * 70)

# Test base model (current)
print("\n📊 BASE MODEL (current):")
bot_base = AutismCareBot('data/autism_care.json')

base_correct = 0
for query, expected in test_cases:
    result = bot_base.get_response(query)
    correct = "✅" if result['tag'] == expected else "❌"
    if result['tag'] == expected:
        base_correct += 1
    print(f"{correct} '{query}' → {result['tag']} ({result['confidence']:.3f})")

print(f"\nBase Accuracy: {base_correct}/{len(test_cases)} ({base_correct/len(test_cases)*100:.1f}%)")

# Test fine-tuned model (if exists)
try:
    print("\n📊 FINE-TUNED MODEL:")
    model_finetuned = SentenceTransformer('./models/finetuned_autism_care')
    
    # Create temporary bot with fine-tuned model
    bot_finetuned = AutismCareBot('data/autism_care.json')
    bot_finetuned.model = model_finetuned
    bot_finetuned.pattern_embeddings, bot_finetuned.pattern_map = bot_finetuned._build_index()
    
    finetuned_correct = 0
    for query, expected in test_cases:
        result = bot_finetuned.get_response(query)
        correct = "✅" if result['tag'] == expected else "❌"
        if result['tag'] == expected:
            finetuned_correct += 1
        print(f"{correct} '{query}' → {result['tag']} ({result['confidence']:.3f})")
    
    print(f"\nFine-tuned Accuracy: {finetuned_correct}/{len(test_cases)} ({finetuned_correct/len(test_cases)*100:.1f}%)")
    
    # Comparison
    print("\n" + "=" * 70)
    print("VERDICT:")
    if finetuned_correct > base_correct:
        print(f"✅ Fine-tuning improved accuracy by {finetuned_correct - base_correct} cases")
        print("Consider using fine-tuned model")
    elif finetuned_correct == base_correct:
        print("⚠️  No improvement from fine-tuning")
        print("Stick with base model (simpler, faster)")
    else:
        print(f"❌ Fine-tuning DECREASED accuracy by {base_correct - finetuned_correct} cases")
        print("DO NOT use fine-tuned model")
    print("=" * 70)
    
except Exception as e:
    print(f"\n⚠️  Fine-tuned model not found: {e}")
    print("Run finetune_sentence_transformer.py first")
