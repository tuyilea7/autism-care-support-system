"""
Test accuracy of FINE-TUNED model with train/test split
"""
import json
import random
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, classification_report
from sklearn.metrics.pairwise import cosine_similarity

print("="*70)
print("FINE-TUNED MODEL ACCURACY TEST")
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

# Split data (80/20)
X_train, X_test, y_train, y_test = train_test_split(
    all_patterns, all_labels, test_size=0.2, random_state=42, stratify=all_labels
)

print(f"Training set: {len(X_train)} patterns")
print(f"Testing set: {len(X_test)} patterns")

# Load FINE-TUNED model
print("\nLoading fine-tuned model...")
model = SentenceTransformer('models/finetuned-autism-care')

# Encode training and test data
print("Encoding training data...")
train_embeddings = model.encode(X_train, convert_to_numpy=True)

print("Encoding test data...")
test_embeddings = model.encode(X_test, convert_to_numpy=True)

# Make predictions
print("\nMaking predictions...")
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
print("FINE-TUNED MODEL RESULTS")
print("="*70)
print(f"Accuracy:  {accuracy*100:.2f}%")
print(f"Precision: {precision*100:.2f}%")
print(f"Recall:    {recall*100:.2f}%")
print(f"F1-Score:  {f1*100:.2f}%")

# Confidence analysis
avg_confidence = np.mean(confidences)
high_conf = sum(1 for c in confidences if c >= 0.70)
medium_conf = sum(1 for c in confidences if 0.50 <= c < 0.70)
low_conf = sum(1 for c in confidences if 0.30 <= c < 0.50)
very_low_conf = sum(1 for c in confidences if c < 0.30)

print(f"\nAverage Confidence: {avg_confidence:.3f} ({avg_confidence*100:.1f}%)")
print(f"\nConfidence Distribution:")
print(f"  High (≥0.70):      {high_conf:3d} ({high_conf/len(confidences)*100:.1f}%)")
print(f"  Medium (0.50-0.69): {medium_conf:3d} ({medium_conf/len(confidences)*100:.1f}%)")
print(f"  Low (0.30-0.49):    {low_conf:3d} ({low_conf/len(confidences)*100:.1f}%)")
print(f"  Very Low (<0.30):   {very_low_conf:3d} ({very_low_conf/len(confidences)*100:.1f}%)")

# Per-intent performance
print("\n" + "="*70)
print("PER-INTENT PERFORMANCE")
print("="*70)

report = classification_report(y_test, predictions, output_dict=True, zero_division=0)

# Sort by F1-score
intent_scores = []
for intent_tag, metrics in report.items():
    if intent_tag not in ['accuracy', 'macro avg', 'weighted avg']:
        intent_scores.append({
            'intent': intent_tag,
            'precision': metrics['precision'],
            'recall': metrics['recall'],
            'f1': metrics['f1-score'],
            'support': int(metrics['support'])
        })

intent_scores.sort(key=lambda x: x['f1'], reverse=True)

# Top performers
print("\nTop Performing Intents (F1 ≥ 0.70):")
print(f"{'Intent':<35} {'Precision':>10} {'Recall':>10} {'F1':>10} {'Support':>10}")
print("-" * 70)
for item in intent_scores:
    if item['f1'] >= 0.70:
        print(f"{item['intent']:<35} {item['precision']:>10.2f} {item['recall']:>10.2f} {item['f1']:>10.2f} {item['support']:>10}")

# Medium performers
print("\nMedium Performing Intents (0.50 ≤ F1 < 0.70):")
print(f"{'Intent':<35} {'Precision':>10} {'Recall':>10} {'F1':>10} {'Support':>10}")
print("-" * 70)
for item in intent_scores:
    if 0.50 <= item['f1'] < 0.70:
        print(f"{item['intent']:<35} {item['precision']:>10.2f} {item['recall']:>10.2f} {item['f1']:>10.2f} {item['support']:>10}")

# Low performers
print("\nIntents Needing Improvement (F1 < 0.50):")
print(f"{'Intent':<35} {'Precision':>10} {'Recall':>10} {'F1':>10} {'Support':>10}")
print("-" * 70)
for item in intent_scores:
    if item['f1'] < 0.50:
        print(f"{item['intent']:<35} {item['precision']:>10.2f} {item['recall']:>10.2f} {item['f1']:>10.2f} {item['support']:>10}")

print("\n" + "="*70)
print("TEST COMPLETED")
print("="*70)
