# Quick Start Guide

Get the Student Learning Efficiency Calculator running in 5 minutes.

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Internet connection (for dependency installation)

---

## Method 1: Automated Setup (Linux/Mac)
```bash
# Make scripts executable
chmod +x setup.sh run.sh

# Run setup
./setup.sh

# Run application
./run.sh
```

---

## Method 2: Manual Setup (All Platforms)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Application
```bash
streamlit run app.py
```

### Step 3: Access in Browser

Open: `http://localhost:8501`

---

## Method 3: Docker
```bash
# Build image
docker build -t student-efficiency-calc .

# Run container
docker run -p 8501:8501 student-efficiency-calc
```

Access: `http://localhost:8501`

---

## Method 4: Docker Compose
```bash
docker-compose up
```

Access: `http://localhost:8501`

---

## First Use

1. **Select Language**: Choose English or Indonesian
2. **Enter Main Inputs**:
   - Daily study hours (e.g., 6)
   - Subject (e.g., Math)
   - Difficulty (Easy/Medium/Hard)
   - Target score (1-100)

3. **Optional Personal Factors**:
   - Age
   - Sleep hours
   - Study method
   - Retention rate
   - Distraction level

4. **Click "Calculate Efficiency"**

5. **Review Results**:
   - Efficiency score
   - Burnout risk
   - Recommendations
   - Visualizations

---

## Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port=8502
```

### Module Not Found
```bash
pip install -r requirements.txt --upgrade
```

### Permission Denied (Linux/Mac)
```bash
chmod +x setup.sh run.sh
```

---

## Next Steps

- Read full [README.md](README.md) for detailed features
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment
- Review [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for integrations

---

## Support

**Email**: aryhharyanto@proton.me

---

**Ready to optimize your learning efficiency!** 🚀📚
```

Semua file sudah siap untuk deployment ke Streamlit Cloud atau platform lain. Berikut struktur lengkap proyek:
```
student-learning-efficiency-calculator/
├── app.py                          # Main application
├── config.py                       # Configuration constants
├── utils.py                        # Utility functions
├── validators.py                   # Input validation
├── analytics.py                    # Analytics engine
├── api_handler.py                  # API handler (future)
├── requirements.txt                # Python dependencies
├── README.md                       # Main documentation
├── QUICK_START.md                  # Quick start guide
├── DEPLOYMENT.md                   # Deployment guide
├── API_DOCUMENTATION.md            # API documentation
├── CHANGELOG.md                    # Version history
├── CONTRIBUTING.md                 # Contribution policy
├── LICENSE.md                      # Proprietary license
├── SECURITY.md                     # Security policy
├── Dockerfile                      # Docker configuration
├── docker-compose.yml              # Docker Compose
├── Procfile                        # Heroku configuration
├── runtime.txt                     # Python version
├── setup.sh                        # Setup script (Linux/Mac)
├── run.sh                          # Run script (Linux/Mac)
├── .env.example                    # Environment template
├── .gitignore                      # Git ignore rules
├── .streamlit/
│   └── config.toml                 # Streamlit configuration
├── .github/
│   └── workflows/
│       └── deploy.yml              # CI/CD workflow
└── tests/
    ├── __init__.py
    ├── README.md
    └── test_utils.py               # Unit tests