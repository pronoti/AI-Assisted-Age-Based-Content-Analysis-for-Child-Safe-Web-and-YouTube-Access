import openai
import config

class Explainer:
    def __init__(self):
        openai.api_key = config.OPENAI_API_KEY
    
    def generate_explanation(self, content_data, classification, recommendations):
        if not config.OPENAI_API_KEY:
            return self._fallback_explanation(classification, recommendations)
        
        try:
            prompt = f"""Explain this content safety analysis in simple terms:

Content: {content_data.get('title', 'N/A')}
Risk Category: {classification.get('primary_category', 'unknown')}
Risk Score: {classification.get('max_score', 0):.2f}

Recommendations:
- Children: {recommendations.get('children', {}).get('action', 'N/A')}
- Teens: {recommendations.get('teens', {}).get('action', 'N/A')}
- Adults: {recommendations.get('adults', {}).get('action', 'N/A')}

Provide a brief, clear explanation for parents/guardians."""

            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            return self._fallback_explanation(classification, recommendations)
    
    def _fallback_explanation(self, classification, recommendations):
        category = classification.get('primary_category', 'unknown')
        score = classification.get('max_score', 0)
        
        explanation = f"This content has been analyzed for safety. "
        
        if score < 0.3:
            explanation += "The content appears to be safe with minimal risk detected. "
        elif score < 0.6:
            explanation += f"Moderate risk detected in the category of {category}. "
        else:
            explanation += f"High risk detected in the category of {category}. "
        
        explanation += "Age-appropriate recommendations have been provided based on content analysis."
        
        return explanation
