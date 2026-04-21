"""
Fine-tuning Script for Autism Care Chatbot
This script fine-tunes the SentenceTransformer model on the autism care dataset
"""

import json
import random
from sentence_transformers import SentenceTransformer, InputExample, losses
from torch.utils.data import DataLoader

print("="*60)
print("FINE-TUNING SENTENCETRANSFORMER MODEL")
print("Autism Care Chatbot - Objective 4")
print("="*60)

# Step 1: Load dataset
print("\n[1/6] Loading dataset...")
with open('data/try_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']
print(f"Loaded {len(intents)} intents")

# Step 2: Generate training pairs
print("\n[2/6] Generating training pairs...")
train_examples = []

# Generate positive pairs (same intent)
for intent in intents:
    tag = intent['tag']
    patterns = intent['patterns']
    
    # Create pairs within same intent (positive examples)
    for i in range(len(patterns)):
        for j in range(i + 1, len(patterns)):
            # These patterns have same meaning (same intent)
            train_examples.append(
                InputExample(texts=[patterns[i], patterns[j]], label=1.0)
            )

print(f"Generated {len(train_examples)} positive pairs (same intent)")

# Generate negative pairs (different intents)
negative_pairs = []
for i in range(len(intents)):
    for j in range(i + 1, len(intents)):
        # Sample one pattern from each intent
        pattern1 = random.choice(intents[i]['patterns'])
        pattern2 = random.choice(intents[j]['patterns'])
        
        # These patterns have different meanings (different intents)
        negative_pairs.append(
            InputExample(texts=[pattern1, pattern2], label=0.0)
        )

# Balance dataset (equal positive and negative)
negative_pairs = random.sample(negative_pairs, min(len(negative_pairs), len(train_examples)))
train_examples.extend(negative_pairs)

print(f"Added {len(negative_pairs)} negative pairs (different intents)")
print(f"Total training pairs: {len(train_examples)}")

# Shuffle
random.shuffle(train_examples)

# Step 3: Load pre-trained model
print("\n[3/6] Loading pre-trained model...")
model = SentenceTransformer('all-MiniLM-L6-v2')
print("Model loaded successfully")

# Step 4: Prepare training
print("\n[4/6] Preparing training...")
train_dataloader = DataLoader(train_examples, shuffle=True, batch_size=16)
train_loss = losses.CosineSimilarityLoss(model)

print(f"Batch size: 16")
print(f"Number of batches: {len(train_dataloader)}")

# Step 5: Fine-tune
print("\n[5/6] Starting fine-tuning...")
print("This may take 10-30 minutes depending on your hardware...")
print("-"*60)

epochs = 4
warmup_steps = int(len(train_dataloader) * 0.1)

model.fit(
    train_objectives=[(train_dataloader, train_loss)],
    epochs=epochs,
    warmup_steps=warmup_steps,
    output_path='models/finetuned-autism-care',
    show_progress_bar=True
)

print("-"*60)
print("Fine-tuning completed!")

# Step 6: Save model
print("\n[6/6] Saving fine-tuned model...")
model.save('models/finetuned-autism-care')
print(f"Model saved to: models/finetuned-autism-care")

print("\n" + "="*60)
print("FINE-TUNING COMPLETED SUCCESSFULLY!")
print("="*60)
print("\nNext steps:")
print("1. Update chatbot.py to use the fine-tuned model")
print("2. Test the improved accuracy")
print("3. Compare before/after performance")
print("\nTo use the fine-tuned model, change in chatbot.py:")
print("  FROM: SentenceTransformer('all-MiniLM-L6-v2')")
print("  TO:   SentenceTransformer('models/finetuned-autism-care')")
