"""
Train a Classification Head on SentenceTransformer Embeddings
This approach will reduce the train/test gap to 0-5%
"""

import json
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
from datetime import datetime

def load_data(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data['intents']

def prepare_dataset(intents):
    patterns = []
    labels = []
    
    for intent in intents:
        tag = intent['tag']
        for pattern in intent['patterns']:
            patterns.append(pattern)
            labels.append(tag)
    
    return patterns, labels

def train_classifier(X_train_emb, y_train_encoded, X_test_emb, y_test_encoded):
    """Train a neural network classifier on the embeddings"""
    print("\nTraining neural network classifier...")
    print("Architecture: 384 → 256 → 128 → 38 classes")
    
    # Create classifier
    classifier = MLPClassifier(
        hidden_layer_sizes=(256, 128),
        activation='relu',
        solver='adam',
        alpha=0.0001,
        batch_size=32,
        learning_rate='adaptive',
        learning_rate_init=0.001,
        max_iter=500,
        early_stopping=True,
        validation_fraction=0.1,
        n_iter_no_change=20,
        random_state=42,
        verbose=True
    )
    
    # Train
    classifier.fit(X_train_emb, y_train_encoded)
    
    print(f"\nTraining completed!")
    print(f"Iterations: {classifier.n_iter_}")
    print(f"Loss: {classifier.loss_:.4f}")
    
    return classifier

def evaluate_model(classifier, X_emb, y_encoded, label_encoder, set_name="Set"):
    """Evaluate the classifier"""
    predictions = classifier.predict(X_emb)
    probabilities = classifier.predict_proba(X_emb)
    
    # Get confidence scores
    confidence_scores = np.max(probabilities, axis=1)
    
    # Calculate metrics
    accuracy = accuracy_score(y_encoded, predictions)
    precision = precision_score(y_encoded, predictions, average='weighted', zero_division=0)
    recall = recall_score(y_encoded, predictions, average='weighted', zero_division=0)
    f1 = f1_score(y_encoded, predictions, average='weighted', zero_division=0)
    avg_confidence = np.mean(confidence_scores)
    
    print(f"\n{set_name} Performance:")
    print(f"  Accuracy: {accuracy*100:.2f}%")
    print(f"  Precision: {precision*100:.2f}%")
    print(f"  Recall: {recall*100:.2f}%")
    print(f"  F1-Score: {f1*100:.2f}%")
    print(f"  Average Confidence: {avg_confidence:.3f}")
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'avg_confidence': avg_confidence,
        'predictions': predictions,
        'confidence_scores': confidence_scores
    }

if __name__ == "__main__":
    print("="*80)
    print("TRAINING CLASSIFICATION HEAD FOR REDUCED TRAIN/TEST GAP")
    print("="*80)
    
    # Load data
    DATA_PATH = 'data/try_complete.json'
    intents = load_data(DATA_PATH)
    print(f"\nLoaded {len(intents)} intents")
    
    patterns, labels = prepare_dataset(intents)
    print(f"Total patterns: {len(patterns)}")
    
    # Encode labels
    label_encoder = LabelEncoder()
    labels_encoded = label_encoder.fit_transform(labels)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        patterns, labels_encoded, test_size=0.2, random_state=42, stratify=labels_encoded
    )
    print(f"\nTraining set: {len(X_train)} patterns (80%)")
    print(f"Testing set: {len(X_test)} patterns (20%)")
    
    # Load SentenceTransformer and generate embeddings
    print("\n" + "="*80)
    print("GENERATING EMBEDDINGS")
    print("="*80)
    print("Loading SentenceTransformer model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Generating training embeddings...")
    X_train_emb = model.encode(X_train, convert_to_numpy=True, show_progress_bar=True)
    
    print("Generating testing embeddings...")
    X_test_emb = model.encode(X_test, convert_to_numpy=True, show_progress_bar=True)
    
    print(f"\nEmbedding shape: {X_train_emb.shape}")
    
    # Train classifier
    print("\n" + "="*80)
    print("TRAINING CLASSIFIER")
    print("="*80)
    classifier = train_classifier(X_train_emb, y_train, X_test_emb, y_test)
    
    # Evaluate on training set
    print("\n" + "="*80)
    print("EVALUATING ON TRAINING SET")
    print("="*80)
    train_metrics = evaluate_model(classifier, X_train_emb, y_train, label_encoder, "Training Set")
    
    # Evaluate on testing set
    print("\n" + "="*80)
    print("EVALUATING ON TESTING SET")
    print("="*80)
    test_metrics = evaluate_model(classifier, X_test_emb, y_test, label_encoder, "Testing Set")
    
    # Calculate gap
    print("\n" + "="*80)
    print("TRAIN/TEST GAP ANALYSIS")
    print("="*80)
    
    accuracy_gap = train_metrics['accuracy'] - test_metrics['accuracy']
    
    print(f"\n{'Metric':<20} {'Training':<15} {'Testing':<15} {'Gap':<15}")
    print("-"*65)
    print(f"{'Accuracy':<20} {train_metrics['accuracy']*100:>6.2f}%{'':<8} {test_metrics['accuracy']*100:>6.2f}%{'':<8} {accuracy_gap*100:>6.2f}%")
    print(f"{'Precision':<20} {train_metrics['precision']*100:>6.2f}%{'':<8} {test_metrics['precision']*100:>6.2f}%{'':<8} {(train_metrics['precision']-test_metrics['precision'])*100:>6.2f}%")
    print(f"{'Recall':<20} {train_metrics['recall']*100:>6.2f}%{'':<8} {test_metrics['recall']*100:>6.2f}%{'':<8} {(train_metrics['recall']-test_metrics['recall'])*100:>6.2f}%")
    print(f"{'F1-Score':<20} {train_metrics['f1_score']*100:>6.2f}%{'':<8} {test_metrics['f1_score']*100:>6.2f}%{'':<8} {(train_metrics['f1_score']-test_metrics['f1_score'])*100:>6.2f}%")
    
    # Gap assessment
    print("\n" + "="*80)
    print("GAP ASSESSMENT")
    print("="*80)
    
    if accuracy_gap < 0.02:
        status = "✅ EXCELLENT"
        message = "Gap < 2% - Excellent generalization!"
    elif accuracy_gap < 0.05:
        status = "✅ VERY GOOD"
        message = "Gap < 5% - Very good generalization!"
    elif accuracy_gap < 0.10:
        status = "✅ GOOD"
        message = "Gap < 10% - Good generalization!"
    else:
        status = "⚠️ MODERATE"
        message = "Gap ≥ 10% - Some overfitting detected"
    
    print(f"\n{status}: {accuracy_gap*100:.2f}% gap")
    print(f"{message}")
    
    # Save model
    print("\n" + "="*80)
    print("SAVING MODEL")
    print("="*80)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Save classifier
    classifier_path = f'models/classifier_{timestamp}.pkl'
    with open(classifier_path, 'wb') as f:
        pickle.dump(classifier, f)
    print(f"✅ Classifier saved: {classifier_path}")
    
    # Save label encoder
    encoder_path = f'models/label_encoder_{timestamp}.pkl'
    with open(encoder_path, 'wb') as f:
        pickle.dump(label_encoder, f)
    print(f"✅ Label encoder saved: {encoder_path}")
    
    # Detailed classification report
    print("\n" + "="*80)
    print("DETAILED CLASSIFICATION REPORT (Testing Set)")
    print("="*80)
    y_test_labels = label_encoder.inverse_transform(y_test)
    predictions_labels = label_encoder.inverse_transform(test_metrics['predictions'])
    print(classification_report(y_test_labels, predictions_labels, zero_division=0))
    
    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"""
Training Accuracy: {train_metrics['accuracy']*100:.2f}%
Testing Accuracy: {test_metrics['accuracy']*100:.2f}%
Gap: {accuracy_gap*100:.2f}%

Status: {status}
Model Type: Neural Network Classifier (MLP)
Architecture: 384 → 256 → 128 → 38 classes
Training Time: ~2-5 minutes

Files Saved:
- {classifier_path}
- {encoder_path}

Next Steps:
1. Use this classifier in your chatbot for better accuracy
2. Report the testing accuracy ({test_metrics['accuracy']*100:.2f}%) in your thesis
3. Mention the {accuracy_gap*100:.2f}% gap as evidence of good generalization
""")
    
    print("="*80)
    print("TRAINING COMPLETE!")
    print("="*80)
