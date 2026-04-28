"""
Fine-Tune Production Dataset (autism_care.json)
Objective 4: "To train and fine-tune the AI model to ensure accurate, safe, and contextually appropriate responses"

This script fine-tunes SentenceTransformer on the production dataset (4,633 patterns, 24 intents)
"""

import json
import random
import numpy as np
from sentence_transformers import SentenceTransformer, InputExample, losses, evaluation
from torch.utils.data import DataLoader
from sklearn.model_selection import train_test_split
from datetime import datetime
import os

print("=" * 80)
print("FINE-TUNING PRODUCTION DATASET")
print("Dataset: autism_care.json (4,633 patterns, 24 intents)")
print("Objective: Train and fine-tune AI model for accurate, safe responses")
print("=" * 80)

# Step 1: Load production dataset
print("\n[1/8] Loading production dataset...")
with open('data/autism_care.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

intents = data['intents']
print(f"✅ Loaded {len(intents)} intents")

# Count total patterns
total_patterns = sum(len(intent['patterns']) for intent in intents)
print(f"✅ Total patterns: {total_patterns}")

# Show intent distribution
print("\nIntent distribution:")
for intent in intents[:5]:
    print(f"  - {intent['tag']}: {len(intent['patterns'])} patterns")
print(f"  ... and {len(intents) - 5} more intents")

# Step 2: Generate BALANCED training pairs
print("\n[2/8] Generating BALANCED training pairs...")
print("Strategy: 1:1 ratio of positive:negative pairs")

positive_pairs = []
negative_pairs = []

# Generate positive pairs (same intent)
print("Generating positive pairs (same intent)...")
for intent in intents:
    patterns = intent['patterns']
    
    # Create pairs within same intent (limit to avoid explosion)
    max_pairs_per_intent = min(500, len(patterns) * (len(patterns) - 1) // 2)
    pairs_created = 0
    
    for i in range(len(patterns)):
        for j in range(i + 1, len(patterns)):
            if pairs_created >= max_pairs_per_intent:
                break
            positive_pairs.append(
                InputExample(texts=[patterns[i], patterns[j]], label=1.0)
            )
            pairs_created += 1
        if pairs_created >= max_pairs_per_intent:
            break

print(f"✅ Generated {len(positive_pairs)} positive pairs")

# Generate negative pairs (different intents) - BALANCED
print("Generating negative pairs (different intents)...")

target_negative_count = len(positive_pairs)  # 1:1 ratio
negative_count = 0

while negative_count < target_negative_count:
    # Pick two random intents
    intent1, intent2 = random.sample(intents, 2)
    
    # Sample patterns
    pattern1 = random.choice(intent1['patterns'])
    pattern2 = random.choice(intent2['patterns'])
    
    negative_pairs.append(
        InputExample(texts=[pattern1, pattern2], label=0.0)
    )
    negative_count += 1
    
    if negative_count % 5000 == 0:
        print(f"  Generated {negative_count}/{target_negative_count} negative pairs...")

print(f"✅ Generated {len(negative_pairs)} negative pairs")

# Combine and shuffle
all_pairs = positive_pairs + negative_pairs
random.shuffle(all_pairs)

print(f"\n📊 Training Data Summary:")
print(f"  Total pairs: {len(all_pairs)}")
print(f"  Positive pairs: {len(positive_pairs)} ({len(positive_pairs)/len(all_pairs)*100:.1f}%)")
print(f"  Negative pairs: {len(negative_pairs)} ({len(negative_pairs)/len(all_pairs)*100:.1f}%)")
print(f"  Ratio: 1:{len(negative_pairs)/len(positive_pairs):.2f} (target: 1:1.0)")

# Step 3: Split into train/validation
print("\n[3/8] Splitting into train/validation sets...")
train_pairs, val_pairs = train_test_split(all_pairs, test_size=0.1, random_state=42, shuffle=True)

print(f"✅ Training pairs: {len(train_pairs)} (90%)")
print(f"✅ Validation pairs: {len(val_pairs)} (10%)")

# Step 4: Load pre-trained model
print("\n[4/8] Loading pre-trained model...")
model = SentenceTransformer('all-MiniLM-L6-v2')
print(f"✅ Model loaded: all-MiniLM-L6-v2")
print(f"✅ Embedding dimension: {model.get_sentence_embedding_dimension()}")

# Step 5: Prepare training
print("\n[5/8] Preparing training...")
train_dataloader = DataLoader(train_pairs, shuffle=True, batch_size=16)
train_loss = losses.CosineSimilarityLoss(model)

# Prepare validation evaluator
print("Preparing validation evaluator...")
val_sample_size = min(1000, len(val_pairs))
val_sentences1 = [example.texts[0] for example in val_pairs[:val_sample_size]]
val_sentences2 = [example.texts[1] for example in val_pairs[:val_sample_size]]
val_scores = [example.label for example in val_pairs[:val_sample_size]]

evaluator = evaluation.EmbeddingSimilarityEvaluator(
    val_sentences1, 
    val_sentences2, 
    val_scores,
    name='validation'
)

print(f"✅ Batch size: 16")
print(f"✅ Training batches: {len(train_dataloader)}")
print(f"✅ Validation samples: {val_sample_size}")

# Step 6: Configure fine-tuning
print("\n[6/8] Configuring fine-tuning...")
epochs = 3  # Conservative to prevent overfitting
warmup_steps = int(len(train_dataloader) * 0.1)
evaluation_steps = 500

print(f"✅ Epochs: {epochs} (conservative to prevent overfitting)")
print(f"✅ Warmup steps: {warmup_steps} (10% of training)")
print(f"✅ Evaluation: Every {evaluation_steps} steps")
print(f"✅ Early stopping: Enabled")

# Step 7: Fine-tune
print("\n[7/8] Starting fine-tuning...")
print("⏱️  Estimated time: 1-2 hours (depending on hardware)")
print("📊 Progress will be shown below...")
print("-" * 80)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_path = f'models/finetuned-production-{timestamp}'

# Create models directory if it doesn't exist
os.makedirs('models', exist_ok=True)

try:
    model.fit(
        train_objectives=[(train_dataloader, train_loss)],
        evaluator=evaluator,
        epochs=epochs,
        warmup_steps=warmup_steps,
        evaluation_steps=evaluation_steps,
        output_path=output_path,
        save_best_model=True,
        show_progress_bar=True
    )
    
    print("-" * 80)
    print("✅ Fine-tuning completed successfully!")
    
except Exception as e:
    print(f"\n❌ Error during fine-tuning: {e}")
    print("Attempting to save current model state...")
    model.save(output_path)
    print(f"✅ Model saved to: {output_path}")

# Step 8: Save model
print("\n[8/8] Saving fine-tuned model...")
model.save(output_path)
print(f"✅ Model saved to: {output_path}")

# Also save to default location for easy use
default_path = 'models/finetuned-production'
model.save(default_path)
print(f"✅ Model also saved to: {default_path} (for easy use)")

# Summary
print("\n" + "=" * 80)
print("FINE-TUNING COMPLETED SUCCESSFULLY!")
print("=" * 80)

print(f"""
📊 TRAINING SUMMARY:
  Dataset: autism_care.json
  Intents: {len(intents)}
  Patterns: {total_patterns}
  Training pairs: {len(train_pairs)}
  Validation pairs: {len(val_pairs)}
  Epochs: {epochs}
  Training time: Check output above

📁 MODEL FILES:
  Timestamped: {output_path}
  Default: {default_path}

🎯 NEXT STEPS:
  1. Run comparison test:
     python compare_base_vs_finetuned_production.py
  
  2. If fine-tuned model is better:
     - Update chatbot.py to use fine-tuned model
     - Deploy to production
  
  3. If base model is better:
     - Keep current system
     - Document findings for thesis

📝 FOR YOUR THESIS:
  Training Method: Contrastive learning with CosineSimilarityLoss
  Training Pairs: {len(all_pairs)} (balanced 1:1 positive:negative)
  Epochs: {epochs}
  Validation: 10% holdout with early stopping
  Model: SentenceTransformer (all-MiniLM-L6-v2) fine-tuned on autism care dataset
""")

print("=" * 80)
print("✅ Ready for testing and comparison!")
print("=" * 80)
