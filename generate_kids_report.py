import pandas as pd
from classifier import ContentClassifier
from tqdm import tqdm

# Age-specific thresholds for kids
KIDS_AGE_GROUPS = {
    '2-5 years': {'threshold': 0.2},
    '6-8 years': {'threshold': 0.3},
    '9-12 years': {'threshold': 0.4}
}

def get_kids_recommendation(max_score, age_group):
    threshold = KIDS_AGE_GROUPS[age_group]['threshold']
    if max_score >= threshold:
        return 'BLOCK'
    else:
        return 'ALLOW'

def analyze_videos():
    # Load Excel file
    df = pd.read_excel('Harmful.xlsx')
    
    # Take first 20 videos
    videos = df.head(20)
    
    # Initialize classifier
    print("Loading classifier model...")
    classifier = ContentClassifier()
    
    results = []
    
    print("\nAnalyzing 20 videos for kids age groups...")
    
    for idx, row in tqdm(videos.iterrows(), total=len(videos)):
        video_id = row['video_id']
        title = row['title']
        
        # Use transcript and description from Excel
        text = f"{title} {row.get('deacription', '')} {row.get('transcript', '')}"
        
        if not text or len(text.strip()) < 10:
            print(f"Skipping {video_id}: No content available")
            continue
        
        # Classify content
        classification = classifier.classify(text)
        max_score = classification['max_score']
        primary_category = classification['primary_category']
        
        # Get recommendations for each kids age group
        result = {
            'video_id': video_id,
            'title': title,
            'risk_score': round(max_score, 3),
            'primary_category': primary_category,
            '2-5_years': get_kids_recommendation(max_score, '2-5 years'),
            '6-8_years': get_kids_recommendation(max_score, '6-8 years'),
            '9-12_years': get_kids_recommendation(max_score, '9-12 years')
        }
        
        # Add individual category scores
        for cat, score in classification['scores'].items():
            result[f'score_{cat}'] = round(score, 3)
        
        results.append(result)
    
    # Save to CSV
    if results:
        df_results = pd.DataFrame(results)
        df_results.to_csv('kids_safety_report.csv', index=False)
        print(f"\nReport generated: kids_safety_report.csv")
        print(f"Total videos analyzed: {len(results)}")
        
        # Print summary
        print("\n=== SUMMARY ===")
        for age_group in ['2-5_years', '6-8_years', '9-12_years']:
            blocked = (df_results[age_group] == 'BLOCK').sum()
            allowed = (df_results[age_group] == 'ALLOW').sum()
            print(f"{age_group.replace('_', ' ')}: {blocked} BLOCKED, {allowed} ALLOWED")
    else:
        print("No results to save.")

if __name__ == '__main__':
    analyze_videos()
