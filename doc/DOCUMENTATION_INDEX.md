# Kids Safety Content Analyzer - Documentation Index

## 📚 Complete Documentation Guide

This document provides an index to all project documentation files.

---

## 🎯 Quick Start

**New to the project?** Start here:
1. Read [README.md](README.md) - Project overview and setup
2. Review [SYSTEM_ARCHITECTURE.md](architecture/SYSTEM_ARCHITECTURE.md) - Understand the system
3. Check [KIDS_AGE_BASED_REPORT_README.md](report/KIDS_AGE_BASED_REPORT_README.md) - Learn about reports
4. Check [KIDS_SAFETY_REPORT_README.md](report/KIDS_SAFETY_REPORT_README.md) - Learn about reports

---

## 📖 Documentation Files

### 1. Project Overview
- **[README.md](../README.md)**
  - Project description and features
  - Setup instructions
  - Usage guide
  - Classification categories and age rules

### 2. System Architecture
- **[SYSTEM_ARCHITECTURE.md](architecture/SYSTEM_ARCHITECTURE.md)** ⭐ **COMPREHENSIVE**
  - Complete system architecture (13 sections)
  - Component details and data flow
  - Technology stack
  - Deployment architecture
  - Security and scalability
  - Performance metrics
  - Future enhancements

- **[ARCHITECTURE_DIAGRAM.md](architecture/ARCHITECTURE_DIAGRAM.md)**
  - Visual architecture diagrams
  - Component interaction flows
  - Technology stack visualization
  - Data flow diagrams

### 3. Report Documentation
- **[KIDS_SAFETY_REPORT_README.md](report/KIDS_SAFETY_REPORT_README.md)**
  - Wide format report documentation
  - One row per video
  - All age groups in columns

- **[AGE_BASED_REPORT_README.md](report/KIDS_AGE_BASED_REPORT_README.md)** ⭐ **RECOMMENDED**
  - Long format report documentation
  - One row per video-age combination
  - Easy filtering and analysis
  - Excel usage examples

---

## 🚀 Scripts & Tools

### Analysis Scripts
1. **generate_kids_report.py**
   - Generates wide format report
   - Output: `kids_safety_report.csv`

2. **generate_age_based_report.py** ⭐ **RECOMMENDED**
   - Generates long format report
   - Output: `kids_age_based_report.csv`

### Core Components
- **classifier.py** - AI classification using toxic-bert
- **content_extractor.py** - Content extraction from Excel/YouTube
- **age_classifier.py** - Age-based rule engine
- **explainer.py** - LLM-based explanations
- **config.py** - Configuration management
- **app.py** - Flask web application

---

## 📊 Output Files

### CSV Reports
1. **kids_safety_report.csv** (Wide Format)
   - 20 rows (one per video)
   - Columns: video_id, title, risk_score, 2-5_years, 6-8_years, 9-12_years, etc.

2. **kids_age_based_report.csv** (Long Format) ⭐ **RECOMMENDED**
   - 60 rows (20 videos × 3 age groups)
   - Columns: video_id, title, age_group, risk_score, prediction, primary_category

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    SYSTEM LAYERS                             │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  INPUT LAYER                                                 │
│  • Excel File (Harmful.xlsx)                                │
│  • YouTube API (optional)                                   │
│                                                              │
│  ↓                                                           │
│                                                              │
│  PROCESSING LAYER                                            │
│  • Content Extraction                                        │
│  • AI Classification (toxic-bert)                           │
│  • Age-Based Rules                                          │
│                                                              │
│  ↓                                                           │
│                                                              │
│  OUTPUT LAYER                                                │
│  • CSV Report Generation                                    │
│  • 60 records (20 videos × 3 age groups)                   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎯 Key Features

✅ **AI-Powered Analysis**
   - Pre-trained toxic-bert model
   - 6 harmful content categories
   - Risk scores (0-1 scale)

✅ **Age-Appropriate Recommendations**
   - 3 age groups: 2-5, 6-8, 9-12 years
   - Configurable thresholds
   - Allowed/Not Allowed predictions

✅ **Flexible Reporting**
   - Two CSV formats (wide & long)
   - Easy filtering and analysis
   - Excel-compatible

✅ **Scalable Architecture**
   - Modular design
   - ~6-7 videos/second throughput
   - GPU acceleration ready

---

## 📈 Results Summary

**From 20 Video Analysis:**
- **2-5 years**: 19 Allowed, 1 Not Allowed (95% safe)
- **6-8 years**: 19 Allowed, 1 Not Allowed (95% safe)
- **9-12 years**: 20 Allowed, 0 Not Allowed (100% safe)

**Flagged Video:**
- iHbkLFpSWUc - "Japanese Movie Ep 17" (Risk: 0.334)

---

## 🔧 Configuration

### Age Thresholds (Configurable)
```python
KIDS_AGE_GROUPS = {
    '2-5': 0.2,   # Block if risk_score ≥ 0.2
    '6-8': 0.3,   # Block if risk_score ≥ 0.3
    '9-12': 0.4   # Block if risk_score ≥ 0.4
}
```

### Classification Categories
- toxic
- obscene
- insult
- threat
- identity_hate
- severe_toxic

---

## 🛠️ Technology Stack

- **Language**: Python 3.12+
- **ML Framework**: Transformers (Hugging Face), PyTorch
- **Data Processing**: Pandas, NumPy
- **Model**: unitary/toxic-bert (~500MB)
- **Web Framework**: Flask (optional)
- **APIs**: YouTube Data API v3, OpenAI (optional)

---

## 📞 Support & Resources

### Documentation Files
- System Architecture: [SYSTEM_ARCHITECTURE.md](architecture/SYSTEM_ARCHITECTURE.md)
- Architecture Diagrams: [ARCHITECTURE_DIAGRAM.md](architecture/ARCHITECTURE_DIAGRAM.md)
- Report Guide: [AGE_BASED_REPORT_README.md](report/KIDS_AGE_BASED_REPORT_README.md)

### External Resources
- toxic-bert Model: https://huggingface.co/unitary/toxic-bert
- YouTube Data API: https://developers.google.com/youtube/v3
- Transformers Library: https://huggingface.co/docs/transformers

---

## 🚀 Quick Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Generate age-based report (recommended)
python generate_age_based_report.py

# Generate wide format report
python generate_kids_report.py

# Run web application
python app.py
```

---

## 📝 Version History

- **v1.0** - Initial release with basic analysis
- **v1.1** - Added age-based CSV report format
- **v1.2** - Complete architecture documentation

---

## 🎓 Learning Path

**For Developers:**
1. Start with [README.md](README.md)
2. Review [SYSTEM_ARCHITECTURE.md](architecture/SYSTEM_ARCHITECTURE.md)
3. Study [ARCHITECTURE_DIAGRAM.md](architecture/ARCHITECTURE_DIAGRAM.md)
4. Explore source code (classifier.py, etc.)

**For Analysts:**
1. Read [AGE_BASED_REPORT_README.md](report/KIDS_AGE_BASED_REPORT_README.md)
2. Open `kids_age_based_report.csv` in Excel
3. Practice filtering and pivot tables
4. Review [KIDS_SAFETY_REPORT_README.md](report/KIDS_SAFETY_REPORT_README.md)

**For Stakeholders:**
1. Review [README.md](../README.md) - Overview
2. Check results in CSV reports
3. Read architecture summary in [SYSTEM_ARCHITECTURE.md](architecture/SYSTEM_ARCHITECTURE.md)

---

## 📄 License & Credits

- **Model**: unitary/toxic-bert (Hugging Face)
- **Framework**: Transformers by Hugging Face
- **Data Processing**: Pandas, NumPy

---

**Last Updated**: 2024-02-20
**Documentation Version**: 1.2
