from transformers import pipeline
import config

class ContentClassifier:
    def __init__(self):
        self.classifier = pipeline(
            "text-classification",
            model="unitary/toxic-bert",
            top_k=None
        )
    
    def classify(self, text):
        if not text or len(text.strip()) < 10:
            return {'scores': {}, 'max_score': 0.0, 'primary_category': 'safe'}
        
        text = text[:512]
        
        try:
            results = self.classifier(text)[0]
            
            scores = {}
            for result in results:
                label = result['label'].lower()
                score = result['score']
                scores[label] = score
            
            max_score = max(scores.values()) if scores else 0.0
            primary_category = max(scores, key=scores.get) if scores else 'safe'
            
            return {
                'scores': scores,
                'max_score': max_score,
                'primary_category': primary_category
            }
        except Exception as e:
            return {'error': str(e), 'scores': {}, 'max_score': 0.0, 'primary_category': 'safe'}
