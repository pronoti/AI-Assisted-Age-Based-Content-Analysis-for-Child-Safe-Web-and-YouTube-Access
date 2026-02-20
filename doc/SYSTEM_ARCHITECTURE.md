# System Architecture - Kids Safety Content Analyzer

## 1. System Overview

The Kids Safety Content Analyzer is an AI-powered decision-support system that analyzes YouTube videos for age-appropriate content using machine learning and rule-based classification.

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Kids Safety Analysis System                      │
└─────────────────────────────────────────────────────────────────────┘
                                    │
        ┌───────────────────────────┼───────────────────────────┐
        │                           │                           │
   ┌────▼────┐                 ┌────▼────┐               ┌─────▼─────┐
   │  Input  │                 │Processing│               │  Output   │
   │  Layer  │                 │  Layer   │               │   Layer   │
   └─────────┘                 └──────────┘               └───────────┘
```

## 2. Architecture Layers

### 2.1 Data Input Layer
```
┌──────────────────────────────────────────────────────────────┐
│                      Data Sources                             │
├──────────────────────────────────────────────────────────────┤
│  • Excel File (Harmful.xlsx)                                 │
│    - Video IDs                                               │
│    - Titles                                                  │
│    - Descriptions                                            │
│    - Transcripts                                             │
│                                                              │
│  • YouTube Data API (Optional)                               │
│    - Real-time video metadata                                │
│    - Video statistics                                        │
└──────────────────────────────────────────────────────────────┘
```

### 2.2 Processing Layer
```
┌──────────────────────────────────────────────────────────────┐
│                   Content Extraction                          │
├──────────────────────────────────────────────────────────────┤
│  content_extractor.py                                        │
│  • Reads video data from Excel                               │
│  • Combines title + description + transcript                 │
│  • Text preprocessing and cleaning                           │
└──────────────────────────────────────────────────────────────┘
                            ↓
┌──────────────────────────────────────────────────────────────┐
│                   AI Classification                           │
├──────────────────────────────────────────────────────────────┤
│  classifier.py                                               │
│  • Model: unitary/toxic-bert (Hugging Face)                 │
│  • Categories: toxic, obscene, insult, threat,              │
│                identity_hate, severe_toxic                   │
│  • Output: Risk scores (0-1) per category                   │
│  • Primary category identification                           │
└──────────────────────────────────────────────────────────────┘
                            ↓
┌──────────────────────────────────────────────────────────────┐
│                Age-Based Classification                       │
├──────────────────────────────────────────────────────────────┤
│  age_classifier.py                                           │
│  • Age Groups: 2-5, 6-8, 9-12 years                         │
│  • Thresholds:                                              │
│    - 2-5 years:  Block if score ≥ 0.2                      │
│    - 6-8 years:  Block if score ≥ 0.3                      │
│    - 9-12 years: Block if score ≥ 0.4                      │
│  • Decision: Allowed / Not Allowed                          │
└──────────────────────────────────────────────────────────────┘
```

### 2.3 Output Layer
```
┌──────────────────────────────────────────────────────────────┐
│                    Report Generation                          │
├──────────────────────────────────────────────────────────────┤
│  generate_age_based_report.py                                │
│  • CSV Format: video_id, title, age_group, risk_score,      │
│                prediction, primary_category                  │
│  • Output: kids_age_based_report.csv                        │
│  • 60 records (20 videos × 3 age groups)                    │
└──────────────────────────────────────────────────────────────┘
```

## 3. Component Architecture

### 3.1 Core Components

```
┌─────────────────────────────────────────────────────────────────┐
│                        Core Components                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────┐      ┌──────────────────┐               │
│  │ ContentExtractor │      │ ContentClassifier│               │
│  ├──────────────────┤      ├──────────────────┤               │
│  │ - extract()      │      │ - classify()     │               │
│  │ - _get_video_id()│      │ - model: BERT    │               │
│  └──────────────────┘      └──────────────────┘               │
│                                                                  │
│  ┌──────────────────┐      ┌──────────────────┐               │
│  │  AgeClassifier   │      │    Explainer     │               │
│  ├──────────────────┤      ├──────────────────┤               │
│  │ - classify()     │      │ - explain()      │               │
│  │ - _get_action()  │      │ - OpenAI GPT     │               │
│  └──────────────────┘      └──────────────────┘               │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 Configuration Management

```
┌─────────────────────────────────────────────────────────────────┐
│                      config.py                                   │
├─────────────────────────────────────────────────────────────────┤
│  • API Keys (YouTube, OpenAI)                                   │
│  • Age Group Definitions                                        │
│  • Risk Thresholds                                              │
│  • Sensitive Categories                                         │
└─────────────────────────────────────────────────────────────────┘
```

## 4. Data Flow Architecture

```
┌─────────────┐
│ Harmful.xlsx│
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────────────────────────────┐
│ Step 1: Data Loading                                        │
│ • Read Excel file with pandas                               │
│ • Extract video_id, title, description, transcript          │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ Step 2: Text Preprocessing                                  │
│ • Combine title + description + transcript                  │
│ • Truncate to 512 tokens (BERT limit)                      │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ Step 3: AI Classification                                   │
│ • toxic-bert model inference                                │
│ • Generate scores for 6 categories                          │
│ • Identify max score and primary category                   │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ Step 4: Age-Based Decision                                  │
│ • Apply age-specific thresholds                             │
│ • Generate Allowed/Not Allowed for each age group          │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ Step 5: Report Generation                                   │
│ • Create CSV with one row per video-age combination         │
│ • Save to kids_age_based_report.csv                        │
└─────────────────────────────────────────────────────────────┘
```

## 5. Technology Stack

### 5.1 Core Technologies
```
┌─────────────────────────────────────────────────────────────┐
│ Programming Language                                         │
│ • Python 3.12+                                              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ Machine Learning                                             │
│ • Transformers (Hugging Face) - 5.2.0                       │
│ • PyTorch - 2.10.0                                          │
│ • Model: unitary/toxic-bert                                 │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ Data Processing                                              │
│ • Pandas - Data manipulation and CSV generation             │
│ • NumPy - Numerical operations                              │
│ • openpyxl - Excel file reading                             │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ APIs (Optional)                                              │
│ • YouTube Data API v3 - Video metadata                      │
│ • OpenAI API - Enhanced explanations                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ Web Framework (Optional)                                     │
│ • Flask 3.0.0 - Web interface                               │
│ • HTML/CSS - Frontend                                        │
└─────────────────────────────────────────────────────────────┘
```

## 6. Deployment Architecture

### 6.1 Local Deployment
```
┌─────────────────────────────────────────────────────────────┐
│                    Local Environment                         │
├─────────────────────────────────────────────────────────────┤
│  • Python virtual environment                                │
│  • Dependencies installed via pip                            │
│  • Model downloaded on first run (~500MB)                   │
│  • Execution: python generate_age_based_report.py           │
└─────────────────────────────────────────────────────────────┘
```

### 6.2 Production Deployment (Future)
```
┌─────────────────────────────────────────────────────────────┐
│                    Cloud Architecture                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐ │
│  │   Frontend   │───▶│   API Layer  │───▶│  ML Service  │ │
│  │  (Web/App)   │    │   (Flask)    │    │   (BERT)     │ │
│  └──────────────┘    └──────────────┘    └──────────────┘ │
│                                                              │
│  ┌──────────────┐    ┌──────────────┐                      │
│  │   Database   │    │  File Storage│                      │
│  │  (Results)   │    │   (Reports)  │                      │
│  └──────────────┘    └──────────────┘                      │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## 7. Security Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Security Measures                         │
├─────────────────────────────────────────────────────────────┤
│  • API Keys stored in .env file (not in version control)    │
│  • PII data handling: Generic placeholders used             │
│  • Input validation: Text length limits                     │
│  • Model security: Pre-trained model from trusted source    │
│  • Data privacy: Local processing, no external data sharing │
└─────────────────────────────────────────────────────────────┘
```

## 8. Scalability Considerations

### 8.1 Current Limitations
- Processes 20 videos in ~4 seconds
- Single-threaded execution
- Local file-based storage

### 8.2 Scaling Options
```
┌─────────────────────────────────────────────────────────────┐
│                    Scaling Strategies                        │
├─────────────────────────────────────────────────────────────┤
│  1. Batch Processing                                         │
│     • Process videos in parallel using multiprocessing      │
│     • Estimated: 4x-8x speedup                              │
│                                                              │
│  2. GPU Acceleration                                         │
│     • Use CUDA-enabled PyTorch                              │
│     • Estimated: 10x-20x speedup                            │
│                                                              │
│  3. Model Optimization                                       │
│     • Use quantized models (INT8)                           │
│     • ONNX runtime for faster inference                     │
│                                                              │
│  4. Distributed Processing                                   │
│     • Deploy on cloud (AWS SageMaker, Azure ML)             │
│     • Kubernetes for container orchestration                │
└─────────────────────────────────────────────────────────────┘
```

## 9. Monitoring & Logging

```
┌─────────────────────────────────────────────────────────────┐
│                    Monitoring Points                         │
├─────────────────────────────────────────────────────────────┤
│  • Model loading time                                        │
│  • Inference time per video                                 │
│  • Classification accuracy metrics                           │
│  • Error rates and exceptions                               │
│  • API quota usage (YouTube, OpenAI)                        │
└─────────────────────────────────────────────────────────────┘
```

## 10. File Structure

```
harmful-video-detection/
├── app.py                          # Flask web application
├── classifier.py                   # AI classification logic
├── content_extractor.py            # Content extraction
├── age_classifier.py               # Age-based rules
├── explainer.py                    # LLM explanations
├── config.py                       # Configuration
├── generate_kids_report.py         # Wide format report
├── generate_age_based_report.py    # Long format report (recommended)
├── evaluate.py                     # Model evaluation
├── requirements.txt                # Dependencies
├── .env                           # API keys (not in git)
├── .env.example                   # Example env file
├── Harmful.xlsx                   # Input data
├── kids_safety_report.csv         # Output (wide format)
├── kids_age_based_report.csv      # Output (long format)
├── README.md                      # Project documentation
├── KIDS_SAFETY_REPORT_README.md   # Report documentation
├── AGE_BASED_REPORT_README.md     # Age-based report docs
└── templates/
    └── index.html                 # Web UI template
```

## 11. Integration Points

```
┌─────────────────────────────────────────────────────────────┐
│                    External Integrations                     │
├─────────────────────────────────────────────────────────────┤
│  • YouTube Data API v3                                       │
│    - Endpoint: youtube.videos().list()                      │
│    - Quota: 10,000 units/day                                │
│                                                              │
│  • OpenAI API (Optional)                                     │
│    - Model: GPT-3.5/4                                       │
│    - Purpose: Enhanced explanations                          │
│                                                              │
│  • Hugging Face Hub                                          │
│    - Model: unitary/toxic-bert                              │
│    - Auto-download on first run                             │
└─────────────────────────────────────────────────────────────┘
```

## 12. Performance Metrics

```
┌─────────────────────────────────────────────────────────────┐
│                    System Performance                        │
├─────────────────────────────────────────────────────────────┤
│  • Model Load Time: ~2-3 seconds                            │
│  • Inference Time: ~0.15 seconds per video                  │
│  • Throughput: ~6-7 videos per second                       │
│  • Memory Usage: ~2GB (model + runtime)                     │
│  • Disk Space: ~500MB (model weights)                       │
└─────────────────────────────────────────────────────────────┘
```

## 13. Future Enhancements

1. **Real-time Analysis**: WebSocket-based live video analysis
2. **Multi-language Support**: Analyze content in multiple languages
3. **Video Frame Analysis**: Computer vision for visual content
4. **Audio Analysis**: Speech-to-text and audio classification
5. **Dashboard**: Interactive web dashboard with charts
6. **API Service**: RESTful API for integration with other systems
7. **Mobile App**: iOS/Android apps for on-the-go analysis
8. **Batch Upload**: Support for bulk video analysis
9. **Custom Models**: Fine-tune models for specific use cases
10. **Reporting**: Automated email/Slack notifications
