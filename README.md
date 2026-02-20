# AI-Based Social Content Safety Analyzer

A web-based decision-support application that analyzes YouTube videos and web pages for age-appropriate content using AI/ML techniques.

## Features

- **Content Extraction**: YouTube videos (via YouTube Data API) and web pages
- **AI Classification**: Pre-trained toxic-bert model for harmful content detection
- **Rule-Based Age Classification**: Age-appropriate recommendations (allow/warn/block)
- **LLM Explanations**: Human-readable explanations via OpenAI GPT
- **Web Interface**: Simple Flask-based UI

## Setup

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Configure API Keys**
```bash
cp .env.example .env
# Edit .env and add your API keys:
# - YOUTUBE_API_KEY (get from Google Cloud Console)
# - OPENAI_API_KEY (optional, for enhanced explanations)
```

3. **Run Application**
```bash
python app.py
```

4. **Access UI**
Open browser to: http://localhost:5000

## Usage

1. Enter a YouTube URL or webpage URL
2. Click "Analyze Content"
3. View classification results and age-based recommendations

## Architecture

- **content_extractor.py**: Extracts text from YouTube/web pages
- **classifier.py**: Toxic-bert model for content classification
- **age_classifier.py**: Rule-based age recommendations
- **explainer.py**: LLM-based explanation generation
- **app.py**: Flask web application

## Classification Categories

- Violence
- Hate speech
- Sexual content
- Drugs
- Self-harm

## Age Groups & Rules

- **Children (0-12)**: Block if risk score > 0.3
- **Teens (13-17)**: Block if > 0.8, Warn if > 0.6
- **Adults (18+)**: Warn if > 0.8, otherwise allow

## Evaluation

Run evaluation script:
```bash
python evaluate.py
```

## Notes

- YouTube API has quota limits (10,000 units/day)
- OpenAI API is optional; fallback explanations provided
- First run downloads the toxic-bert model (~500MB)
