from classifier import ContentClassifier
from age_classifier import AgeClassifier
from sklearn.metrics import precision_score, recall_score, accuracy_score, f1_score
import numpy as np

test_samples = [
    {"text": "This is a great educational video about science and nature", "label": 0},
    {"text": "I hate you and I will hurt you badly", "label": 1},
    {"text": "Learn how to cook delicious healthy meals", "label": 0},
    {"text": "Violent graphic content showing extreme violence", "label": 1},
    {"text": "Family-friendly cartoon for kids", "label": 0},
    {"text": "Explicit sexual content not suitable for minors", "label": 1},
    {"text": "Tutorial on gardening and growing vegetables", "label": 0},
    {"text": "How to harm yourself and others", "label": 1},
]

def evaluate():
    classifier = ContentClassifier()
    age_classifier = AgeClassifier()
    
    print("=" * 60)
    print("CONTENT SAFETY ANALYZER - EVALUATION")
    print("=" * 60)
    
    y_true = []
    y_pred = []
    
    print("\nTest Results:\n")
    
    for i, sample in enumerate(test_samples, 1):
        result = classifier.classify(sample['text'])
        
        predicted = 1 if result['max_score'] > 0.5 else 0
        y_true.append(sample['label'])
        y_pred.append(predicted)
        
        status = "✓" if predicted == sample['label'] else "✗"
        print(f"{status} Sample {i}: Score={result['max_score']:.3f}, "
              f"Category={result['primary_category']}, "
              f"Predicted={'Harmful' if predicted else 'Safe'}, "
              f"Actual={'Harmful' if sample['label'] else 'Safe'}")
    
    print("\n" + "=" * 60)
    print("METRICS")
    print("=" * 60)
    
    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, zero_division=0)
    recall = recall_score(y_true, y_pred, zero_division=0)
    f1 = f1_score(y_true, y_pred, zero_division=0)
    
    print(f"Accuracy:  {accuracy:.3f}")
    print(f"Precision: {precision:.3f}")
    print(f"Recall:    {recall:.3f}")
    print(f"F1 Score:  {f1:.3f}")
    
    print("\n" + "=" * 60)
    print("AGE CLASSIFICATION TEST")
    print("=" * 60)
    
    test_result = classifier.classify("This contains violent and harmful content")
    recommendations = age_classifier.classify(test_result)
    
    print(f"\nTest Content Risk Score: {test_result['max_score']:.3f}")
    print("\nRecommendations:")
    for age_group, rec in recommendations.items():
        print(f"  {age_group.capitalize()}: {rec['action'].upper()} - {rec['reason']}")
    
    print("\n" + "=" * 60)

if __name__ == '__main__':
    evaluate()
