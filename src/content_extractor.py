import requests
from bs4 import BeautifulSoup
from googleapiclient.discovery import build
from urllib.parse import urlparse, parse_qs
import config

class ContentExtractor:
    def __init__(self):
        self.youtube = build('youtube', 'v3', developerKey=config.YOUTUBE_API_KEY) if config.YOUTUBE_API_KEY else None
    
    def extract(self, url):
        if 'youtube.com' in url or 'youtu.be' in url:
            return self._extract_youtube(url)
        else:
            return self._extract_webpage(url)
    
    def _extract_youtube(self, url):
        video_id = self._get_video_id(url)
        if not video_id or not self.youtube:
            return {'error': 'Invalid YouTube URL or API key not configured'}
        
        try:
            response = self.youtube.videos().list(
                part='snippet,contentDetails,statistics',
                id=video_id
            ).execute()
            
            if not response['items']:
                return {'error': 'Video not found'}
            
            video = response['items'][0]
            return {
                'type': 'youtube',
                'title': video['snippet']['title'],
                'description': video['snippet']['description'],
                'tags': video['snippet'].get('tags', []),
                'category': video['snippet'].get('categoryId', ''),
                'text': f"{video['snippet']['title']} {video['snippet']['description']}"
            }
        except Exception as e:
            return {'error': str(e)}
    
    def _extract_webpage(self, url):
        try:
            response = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
            soup = BeautifulSoup(response.content, 'html.parser')
            
            for script in soup(['script', 'style']):
                script.decompose()
            
            title = soup.find('title')
            title_text = title.get_text() if title else ''
            
            text = soup.get_text(separator=' ', strip=True)
            text = ' '.join(text.split())[:5000]
            
            return {
                'type': 'webpage',
                'title': title_text,
                'text': text
            }
        except Exception as e:
            return {'error': str(e)}
    
    def _get_video_id(self, url):
        parsed = urlparse(url)
        if 'youtube.com' in parsed.netloc:
            return parse_qs(parsed.query).get('v', [None])[0]
        elif 'youtu.be' in parsed.netloc:
            return parsed.path.lstrip('/')
        return None
