"""
Training vs Testing Accuracy Comparison
Tests accuracy on both training and testing sets to check for overfitting
"""

import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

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

def split_data(patterns, labels, test_size=0.2, random_state=42):
    X_train, X_test, y_train, y_test = train_test_split(
        patterns, labels, test_size=test_size, random_state=random_state, stratify=labels
    )
    return X_train, X_test, y_train, y_test

def train_model(X_train, y_train):
    print("Loading SentenceTransformer model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Generating embeddings for training data...")
    train_embeddings = model.encode(X_train, convert_to_numpy=True)
    
    return model, train_embeddings, y_train

def test_model(model, train_embeddings, y_train, X_test, y_test, threshold=0.30):
    print("Generating embeddings for test data...")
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

def calculate_metrics(y_true, predictions, confidence_scores):
    accuracy = accuracy_score(y_true, predictions)
    precision = precision_score(y_true, predictions, average='weighted', zero_division=0)
    recall = recall_score(y_true, predictions, average='weighted', zero_division=0)
    f1 = f1_score(y_true, predictions, average='weighted', zero_division=0)
    avg_confidence = np.mean(confidence_scores)
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'avg_confidence': avg_confidence
    }

if __name__ == "__main__":
    print("="*80)
    print("TRAINING vs TESTING ACCURACY COMPARISON")
    print("="*80)
    
    DATA_PATH = 'data/try_complete.json'
    intents = load_data(DATA_PATH)
    print(f"\nLoaded {len(intents)} intents")
    
    patterns, labels = prepare_dataset(intents)
    print(f"Total patterns: {len(patterns)}")
    
    X_train, X_test, y_train, y_test = split_data(patterns, labels, test_size=0.2)
    print(f"\nTraining set: {len(X_train)} patterns (80%)")
    print(f"Testing set: {len(X_test)} patterns (20%)")
    
    print("\n" + "="*80)
    print("TRAINING PHASE")
    print("="*80)
    model, train_embeddings, y_train = train_model(X_train, y_train)
    print("Training completed!")
    
    # Test on TRAINING set
    print("\n" + "="*80)
    print("TESTING ON TRAINING SET (to check memorization)")
    print("="*80)
    train_predictions, train_confidence = test_model(model, train_embeddings, y_train, X_train, y_train)
    train_metrics = calculate_metrics(y_train, train_predictions, train_confidence)
    
    print(f"\nTraining Set Performance:")
    print(f"  Accuracy: {train_metrics['accuracy']*100:.2f}%")
    print(f"  Precision: {train_metrics['precision']*100:.2f}%")
    print(f"  Recall: {train_metrics['recall']*100:.2f}%")
    print(f"  F1-Score: {train_metrics['f1_score']*100:.2f}%")
    print(f"  Average Confidence: {train_metrics['avg_confidence']:.3f}")
    
    # Test on TESTING set
    print("\n" + "="*80)
    print("TESTING ON TESTING SET (real-world performance)")
    print("="*80)
    test_predictions, test_confidence = test_model(model, train_embeddings, y_train, X_test, y_test)
    test_metrics = calculate_metrics(y_test, test_predictions, test_confidence)
    
    print(f"\nTesting Set Performance:")
    print(f"  Accuracy: {test_metrics['accuracy']*100:.2f}%")
    print(f"  Precision: {test_metrics['precision']*100:.2f}%")
    print(f"  Recall: {test_metrics['recall']*100:.2f}%")
    print(f"  F1-Score: {test_metrics['f1_score']*100:.2f}%")
    print(f"  Average Confidence: {test_metrics['avg_confidence']:.3f}")
    
    # Comparison
    print("\n" + "="*80)
    print("COMPARISON & OVERFITTING ANALYSIS")
    print("="*80)
    
    accuracy_gap = train_metrics['accuracy'] - test_metrics['accuracy']
    
    print(f"\n{'Metric':<20} {'Training':<15} {'Testing':<15} {'Gap':<15}")
    print("-"*65)
    print(f"{'Accuracy':<20} {train_metrics['accuracy']*100:>6.2f}%{'':<8} {test_metrics['accuracy']*100:>6.2f}%{'':<8} {accuracy_gap*100:>6.2f}%")
    print(f"{'Precision':<20} {train_metrics['precision']*100:>6.2f}%{'':<8} {test_metrics['precision']*100:>6.2f}%{'':<8} {(train_metrics['precision']-test_metrics['precision'])*100:>6.2f}%")
    print(f"{'Recall':<20} {train_metrics['recall']*100:>6.2f}%{'':<8} {test_metrics['recall']*100:>6.2f}%{'':<8} {(train_metrics['recall']-test_metrics['recall'])*100:>6.2f}%")
    print(f"{'F1-Score':<20} {train_metrics['f1_score']*100:>6.2f}%{'':<8} {test_metrics['f1_score']*100:>6.2f}%{'':<8} {(train_metrics['f1_score']-test_metrics['f1_score'])*100:>6.2f}%")
    print(f"{'Confidence':<20} {train_metrics['avg_confidence']:>6.3f}{'':<9} {test_metrics['avg_confidence']:>6.3f}{'':<9} {train_metrics['avg_confidence']-test_metrics['avg_confidence']:>6.3f}")
    
    print("\n" + "="*80)
    print("OVERFITTING ASSESSMENT")
    print("="*80)
    
    if accuracy_gap < 0.05:  # Less than 5% gap
        print("\n✅ EXCELLENT: Minimal overfitting detected")
        print(f"   Gap: {accuracy_gap*100:.2f}% (< 5%)")
        print("   The model generalizes very well to unseen data.")
    elif accuracy_gap < 0.10:  # 5-10% gap
        print("\n✅ GOOD: Slight overfitting detected")
        print(f"   Gap: {accuracy_gap*100:.2f}% (5-10%)")
        print("   The model generalizes well with minor memorization.")
    elif accuracy_gap < 0.15:  # 10-15% gap
        print("\n⚠️ MODERATE: Some overfitting detected")
        print(f"   Gap: {accuracy_gap*100:.2f}% (10-15%)")
        print("   The model shows some memorization but still generalizes reasonably.")
    else:  # > 15% gap
        print("\n❌ SIGNIFICANT: High overfitting detected")
        print(f"   Gap: {accuracy_gap*100:.2f}% (> 15%)")
        print("   The model is memorizing training data rather than learning patterns.")
    
    print("\n" + "="*80)
    print("INTERPRETATION")
    print("="*80)
    
    print(f"""
Training Accuracy: {train_metrics['accuracy']*100:.2f}%
- This shows how well the model performs on data it has seen during training
- Higher training accuracy indicates the model has learned the training patterns

Testing Accuracy: {test_metrics['accuracy']*100:.2f}%
- This shows how well the model performs on NEW, UNSEEN data
- This is the "real" accuracy you can expect in production
- This is what you should report in your thesis

Gap: {accuracy_gap*100:.2f}%
- Small gap (< 5%): Model generalizes excellently
- Medium gap (5-10%): Model generalizes well
- Large gap (> 10%): Model may be overfitting

Your Model:
- Training: {train_metrics['accuracy']*100:.2f}%
- Testing: {test_metrics['accuracy']*100:.2f}%
- Gap: {accuracy_gap*100:.2f}%
- Status: {'✅ Excellent generalization' if accuracy_gap < 0.05 else '✅ Good generalization' if accuracy_gap < 0.10 else '⚠️ Some overfitting' if accuracy_gap < 0.15 else '❌ Significant overfitting'}
""")
    
    print("="*80)
    print("RECOMMENDATION FOR THESIS")
    print("="*80)
    print(f"""
Report the TESTING accuracy: {test_metrics['accuracy']*100:.2f}%

You can mention:
"The model achieved {train_metrics['accuracy']*100:.2f}% accuracy on the training set and 
{test_metrics['accuracy']*100:.2f}% accuracy on the held-out testing set, with a gap of 
{accuracy_gap*100:.2f}%, indicating {'excellent' if accuracy_gap < 0.05 else 'good' if accuracy_gap < 0.10 else 'moderate'} generalization to unseen data."
""")
    
    print("="*80)
