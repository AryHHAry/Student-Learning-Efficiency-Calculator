# Student Learning Efficiency Calculator

A web-based SaaS prototype tool for calculating student learning efficiency, estimating additional study time needed, and assessing burnout risk.

## Vision

This tool aims to increase awareness and decision-making for efficient education, helping students optimize study time for optimal results.

## Features

- **Efficiency Calculation**: Estimates learning efficiency based on study hours, retention rate, difficulty, and distraction levels
- **Performance Prediction**: Calculates current performance and time needed to reach target scores
- **Burnout Risk Assessment**: Evaluates risk based on study hours, sleep, and distraction factors
- **What-If Scenarios**: Real-time simulation to adjust study hours and see performance changes
- **Visualizations**: Progress charts, time distribution pie charts, and benchmark comparisons
- **Multi-language Support**: English and Indonesian
- **Financial Impact Estimation**: Potential salary boost based on academic performance
- **Optimization Recommendations**: Personalized suggestions for improving study efficiency

## Technology Stack

- Python 3.11+ (tested on 3.11.7)
- Streamlit
- NumPy
- Pandas
- Matplotlib
- Plotly
- SciPy

## Installation & Usage

### Prerequisites

**Python 3.11 or higher required** (Python 3.13 not yet fully supported)
```bash
pip install streamlit numpy pandas matplotlib plotly scipy
```

### Run Locally
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Input Parameters

### Main Inputs
- Daily study hours (0.5-16 hours)
- Subject/Topic (Math, Science, Language, History, Arts, Other)
- Difficulty level (Easy, Medium, Hard)
- Target score (1-100)

### Optional Personal Factors
- Age (10-25)
- Sleep hours per day (3-12 hours)
- Study method (Active Recall, Passive Reading, Spaced Repetition, Practice Testing)
- Retention rate (50-90%)
- Distraction level (Low, Medium, High)

## Output Metrics

- Learning efficiency score
- Current performance estimate (0-100)
- Additional time needed to reach target
- Burnout risk score (0-10) with explanation
- Daily productivity percentage
- Potential financial impact (annual salary boost)
- Personalized optimization recommendations

## Calculation Methodology

Based on educational research from 2023-2026:

- **Efficiency**: `(study_hours × retention_rate × method_bonus) / (difficulty_factor × distraction_factor)`
- **Average retention**: 50-90% per session
- **Additional time**: `(target - current) × difficulty_multiplier / 10`
- **Burnout risk**: Increases with >8 hours study/day and <7 hours sleep

## Deployment

### Streamlit Cloud

1. Ensure `runtime.txt` specifies Python 3.11.7
2. Push to GitHub repository
3. Connect to Streamlit Cloud
4. Deploy automatically

### Heroku

Ensure `runtime.txt` contains: `python-3.11.7`

### Docker

Use provided `Dockerfile` with Python 3.11 base image

## Future Development

- API integration for external tool connectivity
- Anonymized usage logging for aggregate educational insights
- Benchmark validation against real educational studies
- Advanced optimization algorithms
- Integration with educational platforms

## Disclaimer

⚠️ This is a rough estimation tool, not a substitute for teacher consultation or professional academic guidance. All calculations are based on general educational research and may not reflect individual circumstances.

## License & Usage

This is a **non-open-source** proprietary tool. Not for public collaboration, redistribution, or community contributions.

**Created by Ary HH (aryhharyanto@proton.me)**  
For student learning efficiency calculation.

---

© 2026 Ary HH. All rights reserved.