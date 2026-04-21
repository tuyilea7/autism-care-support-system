"""
ML Model Testing and Accuracy Evaluation
This script splits the dataset into train/test sets and evaluates the chatbot's accuracy
"""

import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
import random

# Load dataset
def load_data(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data['intents']

# Prepare data for testing
def prepare_dataset(intents):
    patterns = []
    labels = []
    
    for intent in intents:
        tag = intent['tag']
        for pattern in intent['patterns']:
            patterns.append(pattern)
            labels.append(tag)
    
    return patterns, labels

# Split data into train and test sets
def split_data(patterns, labels, test_size=0.2, random_state=42):
    X_train, X_test, y_train, y_test = train_test_split(
        patterns, labels, test_size=test_size, random_state=random_state, stratify=labels
    )
    return X_train, X_test, y_train, y_test

# Train model (create embeddings)
def train_model(X_train, y_train):
    print("Loading SentenceTransformer model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Generating embeddings for training data...")
    train_embeddings = model.encode(X_train, convert_to_numpy=True)
    
    return model, train_embeddings, y_train

# Test model
def test_model(model, train_embeddings, y_train, X_test, y_test, threshold=0.30):
    print("\nGenerating embeddings for test data...")
    test_embeddings = model.encode(X_test, convert_to_numpy=True)
    
    predictions = []
    confidence_scores = []
    
    print("Making predictions...")
    for test_emb in test_embeddings:
        similarities = cosine_similarity([test_emb], train_embeddings)[0]
        best_idx = np.argmax(similarities)
        best_score = similarities[best_idx]
        
        if best_score >= threshold:
            predicted_tag = y_train[best_idx]
        else:
            predicted_tag = 'fallback'
        
        predictions.append(predicted_tag)
        confidence_scores.append(best_score)
    
    return predictions, confidence_scores

# Calculate metrics
def calculate_metrics(y_test, predictions, confidence_scores):
    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, average='weighted', zero_division=0)
    recall = recall_score(y_test, predictions, average='weighted', zero_division=0)
    f1 = f1_score(y_test, predictions, average='weighted', zero_division=0)
    avg_confidence = np.mean(confidence_scores)
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'avg_confidence': avg_confidence
    }

# Main execution
if __name__ == "__main__":
    print("="*60)
    print("AUTISM CARE CHATBOT - ML ACCURACY TESTING")
    print("="*60)
    
    DATA_PATH = 'data/try_complete.json'
    intents = load_data(DATA_PATH)
    print(f"\nLoaded {len(intents)} intents")
    
    patterns, labels = prepare_dataset(intents)
    print(f"Total patterns: {len(patterns)}")
    print(f"Unique intents: {len(set(labels))}")
    
    X_train, X_test, y_train, y_test = split_data(patterns, labels, test_size=0.2)
    print(f"\nTraining set: {len(X_train)} patterns")
    print(f"Testing set: {len(X_test)} patterns")
    
    print("\n" + "="*60)
    print("TRAINING PHASE")
    print("="*60)
    model, train_embeddings, y_train = train_model(X_train, y_train)
    print("Training completed!")
    
    print("\n" + "="*60)
    print("TESTING PHASE")
    print("="*60)
    predictions, confidence_scores = test_model(model, train_embeddings, y_train, X_test, y_test)
    
    print("\n" + "="*60)
    print("RESULTS")
    print("="*60)
    metrics = calculate_metrics(y_test, predictions, confidence_scores)
    
    print(f"\nAccuracy: {metrics['accuracy']*100:.2f}%")
    print(f"Precision: {metrics['precision']*100:.2f}%")
    print(f"Recall: {metrics['recall']*100:.2f}%")
    print(f"F1-Score: {metrics['f1_score']*100:.2f}%")
    print(f"Average Confidence: {metrics['avg_confidence']:.3f}")
    
    print("\n" + "="*60)
    print("DETAILED CLASSIFICATION REPORT")
    print("="*60)
    print(classification_report(y_test, predictions, zero_division=0))
    
    print("\n" + "="*60)
    print("CONFIDENCE SCORE DISTRIBUTION")
    print("="*60)
    high_conf = sum(1 for s in confidence_scores if s >= 0.70)
    medium_conf = sum(1 for s in confidence_scores if 0.50 <= s < 0.70)
    low_conf = sum(1 for s in confidence_scores if 0.30 <= s < 0.50)
    very_low_conf = sum(1 for s in confidence_scores if s < 0.30)
    
    print(f"High confidence (>=0.70): {high_conf} ({high_conf/len(confidence_scores)*100:.1f}%)")
    print(f"Medium confidence (0.50-0.69): {medium_conf} ({medium_conf/len(confidence_scores)*100:.1f}%)")
    print(f"Low confidence (0.30-0.49): {low_conf} ({low_conf/len(confidence_scores)*100:.1f}%)")
    print(f"Very low (<0.30): {very_low_conf} ({very_low_conf/len(confidence_scores)*100:.1f}%)")
    
    print("\n" + "="*60)
    print("TESTING COMPLETED")
    print("="*60)
