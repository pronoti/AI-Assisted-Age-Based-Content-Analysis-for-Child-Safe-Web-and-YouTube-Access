from flask import Flask, render_template, request, jsonify
from content_extractor import ContentExtractor
from classifier import ContentClassifier
from age_classifier import AgeClassifier
from explainer import Explainer

app = Flask(__name__)

extractor = ContentExtractor()
classifier = ContentClassifier()
age_classifier = AgeClassifier()
explainer = Explainer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    url = data.get('url', '').strip()
    
    if not url:
        return jsonify({'error': 'URL is required'}), 400
    
    content = extractor.extract(url)
    if 'error' in content:
        return jsonify({'error': content['error']}), 400
    
    classification = classifier.classify(content.get('text', ''))
    
    recommendations = age_classifier.classify(classification)
    
    explanation = explainer.generate_explanation(content, classification, recommendations)
    
    return jsonify({
        'content': {
            'title': content.get('title', 'N/A'),
            'type': content.get('type', 'unknown')
        },
        'classification': {
            'primary_category': classification.get('primary_category', 'unknown'),
            'risk_score': round(classification.get('max_score', 0), 3),
            'all_scores': classification.get('scores', {})
        },
        'recommendations': recommendations,
        'explanation': explanation
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
