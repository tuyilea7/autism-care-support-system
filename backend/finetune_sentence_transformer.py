"""
Fine-tune SentenceTransformer on autism care dataset
WARNING: Only do this if current approach isn't working (it is!)
"""
import json
from sentence_transformers import SentenceTransformer, InputExample, losses
from torch.utils.data import DataLoader

# Load dataset
with open('data/autism_care.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Create training examples (pattern pairs from same intent)
train_examples = []
for intent in data['intents']:
    tag = intent['tag']
    patterns = intent['patterns']
    
    # Create positive pairs (same intent)
    for i in range(len(patterns)):
        for j in range(i+1, min(i+10, len(patterns))):  # Limit pairs
            train_examples.append(InputExample(
                texts=[patterns[i], patterns[j]], 
                label=1.0  # Similar
            ))

print(f"Created {len(train_examples)} training examples")

# Load base model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Create dataloader
train_dataloader = DataLoader(train_examples, shuffle=True, batch_size=16)

# Define loss
train_loss = losses.CosineSimilarityLoss(model)

# Fine-tune
print("Fine-tuning... (this may take 30-60 minutes)")
model.fit(
    train_objectives=[(train_dataloader, train_loss)],
    epochs=3,
    warmup_steps=100,
    output_path='./models/finetuned_autism_care'
)

print("✅ Fine-tuning complete!")
print("Model saved to: ./models/finetuned_autism_care")
print("\nTo use: Update chatbot.py to load from './models/finetuned_autism_care'")
