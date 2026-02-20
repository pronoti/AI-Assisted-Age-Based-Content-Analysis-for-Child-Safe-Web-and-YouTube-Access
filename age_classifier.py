import config

class AgeClassifier:
    def classify(self, classification_result):
        max_score = classification_result.get('max_score', 0.0)
        primary_category = classification_result.get('primary_category', 'safe')
        
        recommendations = {}
        
        for age_group in config.AGE_GROUPS.keys():
            action, reason = self._get_action(age_group, max_score, primary_category)
            recommendations[age_group] = {
                'action': action,
                'reason': reason,
                'risk_score': max_score
            }
        
        return recommendations
    
    def _get_action(self, age_group, score, category):
        if category == 'safe' or score < config.RISK_THRESHOLDS['low']:
            return 'allow', 'Content appears safe'
        
        if age_group == 'children':
            if score >= config.RISK_THRESHOLDS['low']:
                return 'block', f'Potentially harmful content detected: {category}'
        
        elif age_group == 'teens':
            if score >= config.RISK_THRESHOLDS['high']:
                return 'block', f'High-risk content detected: {category}'
            elif score >= config.RISK_THRESHOLDS['medium']:
                return 'warn', f'Moderate-risk content detected: {category}'
            else:
                return 'allow', 'Low-risk content'
        
        else:  # adults
            if score >= config.RISK_THRESHOLDS['high']:
                return 'warn', f'High-risk content detected: {category}'
            else:
                return 'allow', 'Content allowed for adults'
        
        return 'allow', 'Content appears safe'
