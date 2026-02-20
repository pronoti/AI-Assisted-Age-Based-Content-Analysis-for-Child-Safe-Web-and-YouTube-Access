# Age-Based Kids Safety Report

## Overview
This report provides a simplified CSV format with one row per video-age combination, making it easy to filter and analyze by specific age groups.

## Generated File
**`kids_age_based_report.csv`**

## CSV Format

### Columns:
1. **video_id** - YouTube video identifier
2. **title** - Video title
3. **age_group** - Age range (2-5, 6-8, or 9-12)
4. **risk_score** - Overall risk score (0-1, higher = more harmful)
5. **prediction** - "Allowed" or "Not Allowed" for this age group
6. **primary_category** - Main harmful category detected

### Example Data:
```csv
video_id,title,age_group,risk_score,prediction,primary_category
gsctY2iPvw0,Video Title Here,2-5,0.030,Allowed,toxic
gsctY2iPvw0,Video Title Here,6-8,0.030,Allowed,toxic
gsctY2iPvw0,Video Title Here,9-12,0.030,Allowed,toxic
iHbkLFpSWUc,Japanese Movie Ep 17,2-5,0.334,Not Allowed,toxic
iHbkLFpSWUc,Japanese Movie Ep 17,6-8,0.334,Not Allowed,toxic
iHbkLFpSWUc,Japanese Movie Ep 17,9-12,0.334,Allowed,toxic
```

## Age-Specific Thresholds
- **2-5 years**: Not Allowed if risk_score ≥ 0.2
- **6-8 years**: Not Allowed if risk_score ≥ 0.3
- **9-12 years**: Not Allowed if risk_score ≥ 0.4

## Results Summary
- **Total Records**: 60 (20 videos × 3 age groups)
- **2-5 years**: 19 Allowed, 1 Not Allowed
- **6-8 years**: 19 Allowed, 1 Not Allowed
- **9-12 years**: 20 Allowed, 0 Not Allowed

## Usage Examples

### Filter by Age Group (Excel/Pandas):
```python
import pandas as pd
df = pd.read_csv('kids_age_based_report.csv')

# Get all videos for 2-5 year olds
toddlers = df[df['age_group'] == '2-5']

# Get blocked videos for 6-8 year olds
blocked_6_8 = df[(df['age_group'] == '6-8') & (df['prediction'] == 'Not Allowed')]

# Get high-risk videos (score > 0.3) for all ages
high_risk = df[df['risk_score'] > 0.3]
```

### Filter in Excel:
1. Open `kids_age_based_report.csv` in Excel
2. Select Data → Filter
3. Filter by `age_group` column to see specific age ranges
4. Filter by `prediction` column to see only "Not Allowed" videos

## How to Generate

Run the script:
```bash
python generate_age_based_report.py
```

To analyze more videos, edit the script and change:
```python
videos = df.head(20)  # Change 20 to desired number
```

## Advantages of This Format
1. **Easy Filtering**: Filter by age group in Excel or any spreadsheet tool
2. **Simple Structure**: One prediction per row
3. **Database-Friendly**: Easy to import into databases
4. **Pivot-Ready**: Can create pivot tables by age group
5. **Comparison**: Easy to compare same video across different ages

## Comparison with Original Format

### Original Format (`kids_safety_report.csv`):
- One row per video
- Separate columns for each age group (2-5_years, 6-8_years, 9-12_years)
- Good for: Seeing all age recommendations at once

### Age-Based Format (`kids_age_based_report.csv`):
- Three rows per video (one per age group)
- Single prediction column
- Good for: Filtering, sorting, and analyzing by specific age groups
