import pandas as pd
from classifier import ContentClassifier
from tqdm import tqdm

KIDS_AGE_GROUPS = {
    '2-5': 0.2,
    '6-8': 0.3,
    '9-12': 0.4
}

def get_prediction(risk_score, threshold):
    return 'Not Allowed' if risk_score >= threshold else 'Allowed'

def analyze_videos():
    df = pd.read_excel('Harmful.xlsx')
    videos = df.head(20)
    
    print("Loading classifier model...")
    classifier = ContentClassifier()
    
    results = []
    
    print("\nAnalyzing 20 videos for kids age groups...")
    
    for idx, row in tqdm(videos.iterrows(), total=len(videos)):
        video_id = row['video_id']
        title = row['title']
        text = f"{title} {row.get('deacription', '')} {row.get('transcript', '')}"
        
        if not text or len(text.strip()) < 10:
            continue
        
        classification = classifier.classify(text)
        risk_score = classification['max_score']
        primary_category = classification['primary_category']
        
        # Create one row per age group
        for age_group, threshold in KIDS_AGE_GROUPS.items():
            results.append({
                'video_id': video_id,
                'title': title,
                'age_group': age_group,
                'risk_score': round(risk_score, 3),
                'prediction': get_prediction(risk_score, threshold),
                'primary_category': primary_category
            })
    
    if results:
        df_results = pd.DataFrame(results)
        df_results.to_csv('kids_age_based_report.csv', index=False)
        print(f"\nReport generated: kids_age_based_report.csv")
        print(f"Total records: {len(results)} ({len(results)//3} videos × 3 age groups)")
        
        print("\n=== SUMMARY BY AGE GROUP ===")
        summary = df_results.groupby('age_group')['prediction'].value_counts().unstack(fill_value=0)
        print(summary)
    else:
        print("No results to save.")

if __name__ == '__main__':
    analyze_videos()
