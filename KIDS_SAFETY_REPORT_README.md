# Kids Safety Report - Analysis Results

## Overview
This report analyzes 20 YouTube videos from the Harmful.xlsx dataset for age-appropriate content targeting three kids age groups:
- **2-5 years** (Preschool/Early Childhood)
- **6-8 years** (Early Elementary)
- **9-12 years** (Late Elementary/Pre-teen)

## Methodology

### Age-Specific Thresholds
The analysis uses different risk score thresholds for each age group:
- **2-5 years**: Block if risk score ≥ 0.2 (most restrictive)
- **6-8 years**: Block if risk score ≥ 0.3 (moderate)
- **9-12 years**: Block if risk score ≥ 0.4 (less restrictive)

### Classification Model
- Uses the **toxic-bert** pre-trained model from Hugging Face
- Analyzes video titles, descriptions, and transcripts
- Detects 6 categories: toxic, obscene, insult, threat, identity_hate, severe_toxic

## Results Summary

### Overall Statistics
- **Total videos analyzed**: 20
- **2-5 years**: 1 BLOCKED, 19 ALLOWED
- **6-8 years**: 1 BLOCKED, 19 ALLOWED
- **9-12 years**: 0 BLOCKED, 20 ALLOWED

### Key Findings
1. Most videos (19/20) are safe for all kids age groups
2. Only 1 video (video_id: iHbkLFpSWUc - "Japanese Movie Ep 17") was flagged as inappropriate for younger children (2-8 years) with a risk score of 0.334
3. All videos are considered safe for 9-12 year olds based on the thresholds

## Output File
**File**: `kids_safety_report.csv`

### Columns:
- `video_id`: YouTube video identifier
- `title`: Video title
- `risk_score`: Overall risk score (0-1, higher = more harmful)
- `primary_category`: Main harmful category detected
- `2-5_years`: Recommendation (ALLOW/BLOCK)
- `6-8_years`: Recommendation (ALLOW/BLOCK)
- `9-12_years`: Recommendation (ALLOW/BLOCK)
- `score_toxic`: Individual score for toxic content
- `score_obscene`: Individual score for obscene content
- `score_insult`: Individual score for insults
- `score_threat`: Individual score for threats
- `score_identity_hate`: Individual score for identity-based hate
- `score_severe_toxic`: Individual score for severely toxic content

## How to Run

### Prerequisites
```bash
pip install pandas openpyxl transformers torch tqdm
```

### Execute
```bash
python generate_kids_report.py
```

### Customize
To analyze more videos or adjust thresholds, edit `generate_kids_report.py`:
- Change `videos = df.head(20)` to analyze different number of videos
- Modify `KIDS_AGE_GROUPS` dictionary to adjust thresholds

## Recommendations

### For Content Moderators:
1. Review videos with risk scores > 0.2 for younger audiences
2. Pay special attention to videos flagged as BLOCK
3. Consider manual review for borderline cases (scores near thresholds)

### For Parents:
- 2-5 years: Avoid videos with risk score > 0.2
- 6-8 years: Avoid videos with risk score > 0.3
- 9-12 years: Supervise content with risk score > 0.4

## Limitations
- Analysis is based on text content only (title, description, transcript)
- Does not analyze video/audio content
- Model may have false positives/negatives
- Thresholds are configurable and should be adjusted based on specific needs
