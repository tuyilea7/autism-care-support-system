"""
CORRECT Fine-tuning for Intent Classification
Trains the model to match patterns to intents (the actual chatbot task)
"""

import json
import random
import numpy as np
from sentence_transformers import SentenceTransformer, InputExample, losses
from torch.utils.data import DataLoader
from sklearn.model_selection import train_test_split
from datetime import datetime

print("="*80)
print("FINE-TUNING FOR INTENT CLASSIFICATION")
print("="*80)

# Load dataset
print("\n[1/6] Loading dataset...")
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']
print(f"Loaded {len(intents)} intents")

# Prepare data
print("\n[2/6] Preparing training data...")
all_patterns = []
all_labels = []

for intent in intents:
    for pattern in intent['patterns']:
        all_patterns.append(pattern)
        all_labels.append(intent['tag'])

print(f"Total patterns: {len(all_patterns)}")

# Split train/test
train_patterns, test_patterns, train_labels, test_labels = train_test_split(
    all_patterns, all_labels, test_size=0.2, random_state=42, stratify=all_labels
)

print(f"Training: {len(train_patterns)}, Testing: {len(test_patterns)}")

# Create contrastive pairs
print("\n[3/6] Creating contrastive training pairs...")
train_examples = []

# Group patterns by intent
intent_patterns = {}
for pattern, label in zip(train_patterns, train_labels):
    if label not in intent_patterns:
        intent_patterns[label] = []
    intent_patterns[label].append(pattern)

# Create positive pairs (same intent)
positive_count = 0
for intent_tag, patterns in intent_patterns.items():
    for i in range(len(patterns)):
        for j in range(i + 1, min(i + 6, len(patterns))):  # Limit pairs per pattern
            train_examples.append(
                InputExample(texts=[patterns[i], patterns[j]], label=1.0)
            )
            positive_count += 1

print(f"Positive pairs: {positive_count}")

# Create negative pairs (different intents)
negative_count = 0
target_negatives = positive_count  # 1:1 ratio

intent_list = list(intent_patterns.keys())
while negative_count < target_negatives:
    intent1, intent2 = random.sample(intent_list, 2)
    pattern1 = random.choice(intent_patterns[intent1])
    pattern2 = random.choice(intent_patterns[intent2])
    
    train_examples.append(
        InputExample(texts=[pattern1, pattern2], label=0.0)
    )
    negative_count += 1

print(f"Negative pairs: {negative_count}")
print(f"Total pairs: {len(train_examples)}")

# Shuffle
random.shuffle(train_examples)

# Load model
print("\n[4/6] Loading pre-trained model...")
model = SentenceTransformer('all-MiniLM-L6-v2')
print("Model loaded")

# Prepare training
print("\n[5/6] Preparing training...")
train_dataloader = DataLoader(train_examples, shuffle=True, batch_size=16)
train_loss = losses.CosineSimilarityLoss(model)

print(f"Batches: {len(train_dataloader)}")
print(f"Epochs: 3")
print("\nStarting training (this will take 1-2 hours)...")
print("-"*80)

# Train
epochs = 3
warmup_steps = int(len(train_dataloader) * 0.1)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_path = f'models/finetuned-classification-{timestamp}'

model.fit(
    train_objectives=[(train_dataloader, train_loss)],
    epochs=epochs,
    warmup_steps=warmup_steps,
    output_path=output_path,
    show_progress_bar=True
)

print("-"*80)
print("Training completed!")

# Save
print("\n[6/6] Saving model...")
model.save(output_path)
model.save('models/finetuned-autism-care')  # Default location

print(f"\nModel saved to:")
print(f"  - {output_path}")
print(f"  - models/finetuned-autism-care")

print("\n" + "="*80)
print("FINE-TUNING COMPLETED!")
print("="*80)
print("\nNext: Run test_finetuned_accuracy.py to check results")
