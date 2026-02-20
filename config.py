import os
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY', '')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

SENSITIVE_CATEGORIES = ['violence', 'hate_speech', 'sexual_content', 'drugs', 'self_harm']

AGE_GROUPS = {
    'children': {'min': 0, 'max': 12},
    'teens': {'min': 13, 'max': 17},
    'adults': {'min': 18, 'max': 999}
}

RISK_THRESHOLDS = {
    'low': 0.3,
    'medium': 0.6,
    'high': 0.8
}
