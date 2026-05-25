# Cloud Deployment Guide (Google Cloud Run)

## Overview

This guide shows how to deploy your app to Google Cloud Run for free/cheap hosting.

**Cost**: $0-10/month for 1,000+ documents/month

## Architecture

```
User
  ↓
Streamlit Cloud (Frontend) - FREE
  ↓
Google Cloud Run (API Server) - $5/month
  ├─ Ollama (Simplification)
  └─ LibreTranslate (Translation)
```

## Prerequisites

1. **GitHub Account** (for automatic deployments)
2. **Google Cloud Account** (free $300 credits)
3. **Docker installed** (or use Cloud Build)

## Step 1: Create Google Cloud Project

```bash
# 1. Go to https://console.cloud.google.com
# 2. Create new project
#    - Name: "multilingual-simplifier"
#    - Click Create

# 3. Enable Cloud Run API
# 4. Enable Container Registry
# 5. Create service account (for CI/CD)
```

Or use gcloud CLI:

```bash
# Install gcloud: https://cloud.google.com/sdk/docs/install

# Create project
gcloud projects create multilingual-simplifier --name="Multilingual Simplifier"

# Set as default
gcloud config set project multilingual-simplifier

# Enable APIs
gcloud services enable run.googleapis.com
gcloud services enable compute.googleapis.com
```

## Step 2: Prepare Docker Container

Create `docker/Dockerfile`:

```dockerfile
# Multi-stage build to keep image small
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY streamlit_app.py .
COPY simplification_engine.py .
COPY translation_engine.py .

# Create .streamlit config directory
RUN mkdir -p ~/.streamlit

# Create streamlit config
RUN echo "\
[client] \n\
showErrorDetails = false \n\
[server] \n\
maxUploadSize = 200 \n\
headless = true \n\
port = 8080 \n\
enableCORS = false \n\
" > ~/.streamlit/config.toml

# Expose port 8080 (Cloud Run requirement)
EXPOSE 8080

# Run app
CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8080"]
```

Create `docker/.dockerignore`:

```
.git
.gitignore
__pycache__
*.pyc
*.pyo
.env
.venv
venv/
.DS_Store
test_data/
```

## Step 3: Deploy to Cloud Run

### Option A: Using gcloud CLI (Simplest)

```bash
# 1. Navigate to repo
cd multilingual-doc-simplifier

# 2. Deploy
gcloud run deploy multilingual-simplifier \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 2Gi \
  --cpu 1 \
  --timeout 3600

# 3. Wait for deployment (5-10 min)
# 4. Get URL from output
```

### Option B: Using GitHub Actions (Auto-Deploy)

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Cloud Run

on:
  push:
    branches:
      - main

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Authenticate to Google Cloud
      uses: google-github-actions/auth@v1
      with:
        credentials_json: ${{ secrets.GCP_SA_KEY }}
    
    - name: Set up Cloud SDK
      uses: google-github-actions/setup-gcloud@v1
    
    - name: Build and push Docker image
      run: |
        gcloud builds submit \
          --tag gcr.io/${{ secrets.GCP_PROJECT_ID }}/multilingual-simplifier
    
    - name: Deploy to Cloud Run
      run: |
        gcloud run deploy multilingual-simplifier \
          --image gcr.io/${{ secrets.GCP_PROJECT_ID }}/multilingual-simplifier \
          --platform managed \
          --region us-central1 \
          --allow-unauthenticated \
          --memory 2Gi
```

Add GitHub Secrets:

```bash
# 1. Create service account key in GCP Console
# 2. Go to GitHub Repo Settings → Secrets
# 3. Add:
#    GCP_PROJECT_ID = your-project-id
#    GCP_SA_KEY = (paste JSON key)
```

## Step 4: Deploy Streamlit Frontend (FREE)

```bash
# 1. Go to https://share.streamlit.io
# 2. Sign in with GitHub
# 3. Click "Deploy an app"
# 4. Select your repo: multilingual-doc-simplifier
# 5. Select branch: main
# 6. Set main file path: streamlit_app.py
# 7. Click Deploy

# Done! It auto-deploys on every push to main
```

## Step 5: Connect Frontend to Backend

Update `streamlit_app.py`:

```python
# At top of file, add environment detection
import os

if os.getenv('STREAMLIT_ENV') == 'production':
    ollama_host = os.getenv('OLLAMA_HOST', 'http://ollama-service:11434')
    translate_host = os.getenv('LIBRETRANSLATE_HOST', 'http://libretranslate-service:5000')
else:
    ollama_host = "http://localhost:11434"
    translate_host = "http://localhost:5000"

# Use these in API calls
```

## Step 6: Monitor Costs

### Cloud Run Pricing

- **Compute**: $0.00001667 per vCPU-second
- **Requests**: $0.40 per million requests
- **Free tier**: 2 million requests/month + 360K vCPU-seconds

### Cost Estimate

```
Scenario: 1,000 documents/month, 30 sec processing each

Compute time: 1,000 × 30 sec = 30,000 vCPU-seconds = 8 vCPU-hours
With 1 CPU: ~$0.03

Requests: 1,000 = <$1

Total: ~$0.05/month (within free tier!)
```

## Troubleshooting

### "Cloud Run service not found"

```bash
# Check deployment status
gcloud run services list

# Check logs
gcloud run services describe multilingual-simplifier

# View logs
gcloud run services logs read multilingual-simplifier --limit 50
```

### "Connection refused" from Streamlit to backend

1. Make sure Cloud Run service is public (allow-unauthenticated)
2. Update service URLs in streamlit_app.py
3. Check firewall rules

### "Out of memory" errors

```bash
# Increase memory
gcloud run deploy multilingual-simplifier \
  --memory 4Gi  # Increase from 2Gi
```

### Slow responses

1. Check if within free tier limits
2. Increase CPU allocation:
   ```bash
   gcloud run deploy multilingual-simplifier \
     --cpu 2  # Increase from 1
   ```
3. Monitor with Cloud Monitoring

## View Logs

```bash
# Real-time logs
gcloud run services logs read multilingual-simplifier --limit 100 --follow

# Specific date
gcloud run services logs read multilingual-simplifier \
  --limit 200 \
  --start-time "2024-05-25T00:00:00Z"
```

## Update Deployment

```bash
# Push to GitHub
git add .
git commit -m "Update app"
git push origin main

# Cloud Run auto-deploys (if using GitHub Actions)
# Or manually:
gcloud run deploy multilingual-simplifier \
  --source .
```

## Roll Back

```bash
# List revisions
gcloud run revisions list --service multilingual-simplifier

# Deploy specific revision
gcloud run deploy multilingual-simplifier \
  --revision <REVISION_ID>
```

## Next Steps

1. ✅ Deploy backend to Cloud Run
2. ✅ Deploy frontend to Streamlit Cloud
3. → Test the full workflow
4. → Monitor costs and performance
5. → Gather user feedback

## Quick Reference

| Task | Command |
|------|----------|
| Deploy | `gcloud run deploy multilingual-simplifier --source .` |
| View logs | `gcloud run services logs read multilingual-simplifier --limit 50` |
| List services | `gcloud run services list` |
| Delete service | `gcloud run services delete multilingual-simplifier` |
| Update | Push to GitHub (auto-deploys with Actions) |
