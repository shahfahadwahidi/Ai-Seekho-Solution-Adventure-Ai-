# 🗡️ SAGA AI — Deployment Guide
## AI Choose-Your-Own-Adventure on Google Cloud Run

---

## 📁 Project Structure
```
adventure-ai/
├── main.py           ← FastAPI backend (Anthropic AI)
├── requirements.txt  ← Python dependencies
├── Dockerfile        ← Container config
└── templates/
    └── index.html    ← Full frontend UI
```

---

## 🔑 Step 1: Get Anthropic API Key
1. Go to https://console.anthropic.com
2. Create an API key
3. Copy it — you'll need it in Step 4

---

## ☁️ Step 2: Set Up Google Cloud
```bash
# Install gcloud CLI if not installed
# https://cloud.google.com/sdk/docs/install

# Login
gcloud auth login

# Set your project (replace YOUR_PROJECT_ID)
gcloud config set project YOUR_PROJECT_ID

# Enable required APIs
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable artifactregistry.googleapis.com
```

---

## 🐳 Step 3: Build & Push Docker Image
```bash
# Navigate to project folder
cd adventure-ai

# Build and deploy directly (easiest method)
gcloud run deploy saga-ai \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars ANTHROPIC_API_KEY=YOUR_API_KEY_HERE
```

> ✅ Replace `YOUR_API_KEY_HERE` with your actual Anthropic API key

---

## 🚀 Step 4: Deploy (Alternative — manual build)
```bash
# Build image
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/saga-ai

# Deploy to Cloud Run
gcloud run deploy saga-ai \
  --image gcr.io/YOUR_PROJECT_ID/saga-ai \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars ANTHROPIC_API_KEY=YOUR_API_KEY_HERE
```

---

## ✅ Step 5: Get Your App URL
After deploy, you'll see:
```
Service URL: https://saga-ai-XXXX-uc.a.run.app
```
Open that URL — your app is live! 🎉

---

## 🏆 LinkedIn Post Template
```
🚀 Excited to share my #AISeekho2026 project: SAGA AI!

An interactive AI-powered choose-your-own-adventure story generator 
built with Python FastAPI + Anthropic Claude + Google Cloud Run.

✨ Pick your genre (Fantasy, Horror, Sci-Fi...)
✨ Every choice shapes the story
✨ Fully deployed on @GoogleCloud

🔗 Try it: [YOUR_CLOUD_RUN_URL]

#AISeekho2026 #VibeKaregaPakistan #GoogleCloud #GenerativeAI #Python
```

---

## 🧪 Test Locally (before deploy)
```bash
cd adventure-ai
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key_here
uvicorn main:app --reload --port 8000
# Open http://localhost:8000
```

---

## ⚙️ Tech Stack
| Layer | Technology |
|-------|-----------|
| Backend | FastAPI (Python) |
| AI | Anthropic Claude Sonnet |
| Frontend | Vanilla HTML/CSS/JS |
| Deployment | Google Cloud Run |
| Container | Docker |
