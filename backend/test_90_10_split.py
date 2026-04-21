"""
Test accuracy with 90/10 train-test split
Compare with 80/20 split results
"""
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from sklearn.metrics.pairwise import cosine_similarity

print("="*70)
print("TESTING 90/10 TRAIN-TEST SPLIT")
print("="*70)

# Load dataset
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']

# Prepare data
all_patterns = []
all_labels = []

for intent in intents:
    for pattern in intent['patterns']:
        all_patterns.append(pattern)
        all_labels.append(intent['tag'])

print(f"\nTotal dataset: {len(all_patterns)} patterns from {len(intents)} intents")

# Split data (90/10)
X_train, X_test, y_train, y_test = train_test_split(
    all_patterns, all_labels, test_size=0.1, random_state=42, stratify=all_labels
)

print(f"\n90/10 Split:")
print(f"  Training set: {len(X_train)} patterns ({len(X_train)/len(all_patterns)*100:.1f}%)")
print(f"  Testing set: {len(X_test)} patterns ({len(X_test)/len(all_patterns)*100:.1f}%)")

# Load FINE-TUNED model
print("\nLoading fine-tuned model...")
model = SentenceTransformer('models/finetuned-autism-care')

# Encode training and test data
print("Encoding training data...")
train_embeddings = model.encode(X_train, convert_to_numpy=True)

print("Encoding test data...")
test_embeddings = model.encode(X_test, convert_to_numpy=True)

# Make predictions
print("Making predictions...")
predictions = []
confidences = []

for test_emb in test_embeddings:
    similarities = cosine_similarity([test_emb], train_embeddings)[0]
    best_idx = int(np.argmax(similarities))
    best_score = float(similarities[best_idx])
    
    predictions.append(y_train[best_idx])
    confidences.append(best_score)

# Calculate metrics
accuracy = accuracy_score(y_test, predictions)
precision, recall, f1, support = precision_recall_fscore_support(
    y_test, predictions, average='weighted', zero_division=0
)

print("\n" + "="*70)
print("RESULTS WITH 90/10 SPLIT")
print("="*70)
print(f"Accuracy:  {accuracy*100:.2f}%")
print(f"Precision: {precision*100:.2f}%")
print(f"Recall:    {recall*100:.2f}%")
print(f"F1-Score:  {f1*100:.2f}%")

avg_confidence = np.mean(confidences)
print(f"\nAverage Confidence: {avg_confidence:.3f} ({avg_confidence*100:.1f}%)")

# Now test with 80/20 for comparison
print("\n" + "="*70)
print("COMPARISON: 80/20 SPLIT (Previous Result)")
print("="*70)

X_train_80, X_test_80, y_train_80, y_test_80 = train_test_split(
    all_patterns, all_labels, test_size=0.2, random_state=42, stratify=all_labels
)

print(f"\n80/20 Split:")
print(f"  Training set: {len(X_train_80)} patterns ({len(X_train_80)/len(all_patterns)*100:.1f}%)")
print(f"  Testing set: {len(X_test_80)} patterns ({len(X_test_80)/len(all_patterns)*100:.1f}%)")

train_embeddings_80 = model.encode(X_train_80, convert_to_numpy=True)
test_embeddings_80 = model.encode(X_test_80, convert_to_numpy=True)

predictions_80 = []
confidences_80 = []

for test_emb in test_embeddings_80:
    similarities = cosine_similarity([test_emb], train_embeddings_80)[0]
    best_idx = int(np.argmax(similarities))
    best_score = float(similarities[best_idx])
    
    predictions_80.append(y_train_80[best_idx])
    confidences_80.append(best_score)

accuracy_80 = accuracy_score(y_test_80, predictions_80)
precision_80, recall_80, f1_80, _ = precision_recall_fscore_support(
    y_test_80, predictions_80, average='weighted', zero_division=0
)

print(f"\nAccuracy:  {accuracy_80*100:.2f}%")
print(f"Precision: {precision_80*100:.2f}%")
print(f"Recall:    {recall_80*100:.2f}%")
print(f"F1-Score:  {f1_80*100:.2f}%")

avg_confidence_80 = np.mean(confidences_80)
print(f"\nAverage Confidence: {avg_confidence_80:.3f} ({avg_confidence_80*100:.1f}%)")

# Show comparison
print("\n" + "="*70)
print("COMPARISON SUMMARY")
print("="*70)

improvement = (accuracy - accuracy_80) * 100

print(f"\n{'Metric':<20} {'80/20 Split':<15} {'90/10 Split':<15} {'Difference':<15}")
print("-" * 70)
print(f"{'Accuracy':<20} {accuracy_80*100:<15.2f} {accuracy*100:<15.2f} {improvement:+.2f}%")
print(f"{'Precision':<20} {precision_80*100:<15.2f} {precision*100:<15.2f} {(precision-precision_80)*100:+.2f}%")
print(f"{'Recall':<20} {recall_80*100:<15.2f} {recall*100:<15.2f} {(recall-recall_80)*100:+.2f}%")
print(f"{'F1-Score':<20} {f1_80*100:<15.2f} {f1*100:<15.2f} {(f1-f1_80)*100:+.2f}%")
print(f"{'Confidence':<20} {avg_confidence_80*100:<15.1f} {avg_confidence*100:<15.1f} {(avg_confidence-avg_confidence_80)*100:+.1f}%")

print(f"\n{'Training patterns':<20} {len(X_train_80):<15} {len(X_train):<15} +{len(X_train)-len(X_train_80)}")
print(f"{'Testing patterns':<20} {len(X_test_80):<15} {len(X_test):<15} {len(X_test)-len(X_test_80)}")

print("\n" + "="*70)
print("CONCLUSION")
print("="*70)

if improvement > 0:
    print(f"✓ 90/10 split improved accuracy by {improvement:.2f}%")
    if improvement < 5:
        print("  However, the improvement is modest (< 5%)")
        print("  This is expected because:")
        print("  - The model is already fine-tuned on all data")
        print("  - More training patterns help slightly with matching")
        print("  - But fundamental model understanding doesn't change")
else:
    print(f"✗ 90/10 split did not improve accuracy (changed by {improvement:.2f}%)")
    print("  This is because:")
    print("  - Fewer test samples make evaluation less reliable")
    print("  - The model's capability remains the same")

print("\nTo reach 75-80% accuracy, you need:")
print("1. More data: Add 50-100 patterns per intent")
print("2. More training: 8-10 epochs instead of 4")
print("3. Better balance: Equal positive/negative training pairs")
print("4. Merge intents: Reduce from 38 to 25-30 intents")

print("\n" + "="*70)
