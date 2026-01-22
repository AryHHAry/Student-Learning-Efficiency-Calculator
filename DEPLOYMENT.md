# Deployment Guide - Student Learning Efficiency Calculator

## Python Version Requirements

**IMPORTANT**: 
- **Supported**: Python 3.11.x (Recommended: 3.11.7)
- **Supported**: Python 3.12.x
- **Not Supported**: Python 3.13+ (dependency compatibility issues)

Streamlit Cloud uses Python 3.13 by default, so we specify Python 3.11.7 in `runtime.txt`.

## Local Development

### Prerequisites
- Python 3.11 or 3.12
- pip package manager

### Setup Steps

1. **Clone/Download the project**
```bash
cd your-project-directory
```

2. **Check Python version**
```bash
python3 --version
# Should show 3.11.x or 3.12.x
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
streamlit run app.py
```

5. **Access the application**
Open browser at `http://localhost:8501`

---

## Cloud Deployment Options

### Option 1: Streamlit Community Cloud (Recommended)

**Important**: Streamlit Cloud defaults to Python 3.13. We use `runtime.txt` to specify Python 3.11.7.

1. Ensure `runtime.txt` contains: `python-3.11.7`
2. Create account at https://streamlit.io/cloud
3. Connect GitHub repository (keep private for proprietary code)
4. Select `app.py` as main file
5. Deploy with one click

**Files Required**:
- `requirements.txt` - with compatible versions
- `runtime.txt` - specifying Python 3.11.7
- `.streamlit/config.toml` - Streamlit configuration

### Option 2: Heroku

1. **Ensure `runtime.txt` specifies Python 3.11**
```
python-3.11.7
```

2. **Install Heroku CLI**
```bash
heroku login
```

3. **Ensure `Procfile` exists**
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

4. **Deploy**
```bash
heroku create your-app-name
git push heroku main
```

### Option 3: Docker Deployment

**Dockerfile already specifies Python 3.11-slim**

1. **Build image**
```bash
docker build -t student-efficiency-calc .
```

2. **Run container**
```bash
docker run -p 8501:8501 student-efficiency-calc
```

---

## Troubleshooting

### Dependency Installation Errors

**Issue**: `ModuleNotFoundError: No module named 'distutils'`

**Solution**: This occurs with NumPy 1.24.3 on Python 3.13. 
- Update `requirements.txt` to use `numpy>=1.26.0`
- Specify Python 3.11.7 in `runtime.txt`

**Issue**: Build errors on Streamlit Cloud

**Solution**: 
1. Check `runtime.txt` contains `python-3.11.7`
2. Verify `requirements.txt` uses flexible version constraints (>=)
3. Clear cache and redeploy

### Version Compatibility

If you encounter dependency issues:
```bash
# Update to latest compatible versions
pip install --upgrade streamlit numpy pandas matplotlib plotly scipy
pip freeze > requirements.txt
```

---

## Production Considerations

### Security
- Never commit API keys or secrets
- Use environment variables for sensitive config
- Enable HTTPS for production
- Implement rate limiting for API endpoints

### Performance
- Use caching for expensive calculations
- Optimize data loading
- Monitor resource usage

### Monitoring
- Set up error tracking (e.g., Sentry)
- Monitor uptime (e.g., UptimeRobot)
- Track usage analytics

---

## Support & Contact

For deployment issues or questions:
- Email: aryhharyanto@proton.me
- Check logs in `.streamlit/` directory
- Review Streamlit documentation: https://docs.streamlit.io

---

**Last Updated**: January 22, 2026
**Version**: 1.0.0