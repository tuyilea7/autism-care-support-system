"""
Compare accuracy between base model and fine-tuned model
Run this after fine-tuning completes
"""
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import accuracy_score, precision_recall_fscore_support

print("="*70)
print("MODEL COMPARISON: Base vs Fine-Tuned")
print("="*70)

# Load dataset
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']

# Prepare test data
test_patterns = []
test_labels = []

for intent in intents:
    for pattern in intent['patterns']:
        test_patterns.append(pattern)
        test_labels.append(intent['tag'])

print(f"\nTest dataset: {len(test_patterns)} patterns from {len(intents)} intents")

# Test Base Model
print("\n" + "-"*70)
print("Testing BASE MODEL (all-MiniLM-L6-v2)")
print("-"*70)

base_model = SentenceTransformer('all-MiniLM-L6-v2')
base_embeddings = base_model.encode(test_patterns, convert_to_numpy=True)

base_predictions = []
for i, query_emb in enumerate(base_embeddings):
    similarities = cosine_similarity([query_emb], base_embeddings)[0]
    similarities[i] = -1  # Exclude self
    best_idx = int(np.argmax(similarities))
    base_predictions.append(test_labels[best_idx])

base_accuracy = accuracy_score(test_labels, base_predictions)
base_precision, base_recall, base_f1, _ = precision_recall_fscore_support(
    test_labels, base_predictions, average='weighted', zero_division=0
)

print(f"Accuracy:  {base_accuracy*100:.2f}%")
print(f"Precision: {base_precision*100:.2f}%")
print(f"Recall:    {base_recall*100:.2f}%")
print(f"F1-Score:  {base_f1*100:.2f}%")

# Test Fine-Tuned Model
print("\n" + "-"*70)
print("Testing FINE-TUNED MODEL (models/finetuned-autism-care)")
print("-"*70)

try:
    finetuned_model = SentenceTransformer('models/finetuned-autism-care')
    finetuned_embeddings = finetuned_model.encode(test_patterns, convert_to_numpy=True)
    
    finetuned_predictions = []
    for i, query_emb in enumerate(finetuned_embeddings):
        similarities = cosine_similarity([query_emb], finetuned_embeddings)[0]
        similarities[i] = -1  # Exclude self
        best_idx = int(np.argmax(similarities))
        finetuned_predictions.append(test_labels[best_idx])
    
    finetuned_accuracy = accuracy_score(test_labels, finetuned_predictions)
    finetuned_precision, finetuned_recall, finetuned_f1, _ = precision_recall_fscore_support(
        test_labels, finetuned_predictions, average='weighted', zero_division=0
    )
    
    print(f"Accuracy:  {finetuned_accuracy*100:.2f}%")
    print(f"Precision: {finetuned_precision*100:.2f}%")
    print(f"Recall:    {finetuned_recall*100:.2f}%")
    print(f"F1-Score:  {finetuned_f1*100:.2f}%")
    
    # Show improvement
    print("\n" + "="*70)
    print("IMPROVEMENT ANALYSIS")
    print("="*70)
    
    accuracy_improvement = (finetuned_accuracy - base_accuracy) * 100
    precision_improvement = (finetuned_precision - base_precision) * 100
    recall_improvement = (finetuned_recall - base_recall) * 100
    f1_improvement = (finetuned_f1 - base_f1) * 100
    
    print(f"Accuracy improvement:  {accuracy_improvement:+.2f}%")
    print(f"Precision improvement: {precision_improvement:+.2f}%")
    print(f"Recall improvement:    {recall_improvement:+.2f}%")
    print(f"F1-Score improvement:  {f1_improvement:+.2f}%")
    
    if accuracy_improvement > 0:
        print(f"\n✓ Fine-tuning IMPROVED accuracy by {accuracy_improvement:.2f}%")
    else:
        print(f"\n✗ Fine-tuning did not improve accuracy")
    
except Exception as e:
    print(f"ERROR: Could not load fine-tuned model")
    print(f"Reason: {e}")
    print("\nMake sure fine-tuning has completed successfully.")

print("\n" + "="*70)
