# Streamlit Community Cloud Deployment Guide

This file explains how to deploy OmniGraph-RAG to Streamlit Community Cloud so anyone can use your app directly from GitHub.

## 🚀 Quick Deploy to Streamlit Cloud

### Prerequisites
- GitHub account
- Streamlit Community Cloud account (free at share.streamlit.io)

### Step 1: Push to GitHub

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: OmniGraph-RAG"

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/OmniGraph-RAG.git

# Push to GitHub
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to https://share.streamlit.io/
2. Click "New app"
3. Select your repository: `YOUR_USERNAME/OmniGraph-RAG`
4. Set main file path: `src/app.py`
5. Click "Deploy"

### Step 3: Configure Secrets

In Streamlit Cloud dashboard:

1. Click on your app
2. Go to "Settings" → "Secrets"
3. Add your secrets in TOML format:

```toml
# .streamlit/secrets.toml format
GROQ_API_KEY = "gsk_your_groq_api_key_here"
NEO4J_URI = "bolt://your-neo4j-uri:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "your_password"
CHROMA_PERSIST_DIRECTORY = "./chroma_db"
```

### Step 4: Your App is Live! 🎉

Your app will be available at:
```
https://YOUR_USERNAME-omnigraph-rag-src-app-xxxxxx.streamlit.app
```

## 🔗 Adding Badge to README

Add this badge to your README.md to show deployment status:

```markdown
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://YOUR_APP_URL.streamlit.app)
```

## 📝 Important Notes for Cloud Deployment

### Neo4j Cloud Option

Since Streamlit Cloud can't run Neo4j Desktop, use Neo4j AuraDB (free tier):

1. Go to https://neo4j.com/cloud/aura/
2. Create free instance
3. Note connection URI and credentials
4. Update secrets in Streamlit Cloud

### File Persistence

Streamlit Cloud has ephemeral storage. For production:
- Use Neo4j AuraDB for graph data
- Consider cloud storage for ChromaDB (AWS S3, etc.)
- Or use managed vector DB (Pinecone, Weaviate)

## 🎨 Customizing for Your Deployment

### Update Repository Links

In `src/app.py`, update:
```python
st.markdown("[GitHub Repository](https://github.com/YOUR_USERNAME/OmniGraph-RAG)")
```

### Add Analytics

Add Streamlit analytics to track usage:
```python
# In app.py
import streamlit as st
st.set_page_config(
    page_title="OmniGraph-RAG",
    page_icon="🕸️",
    menu_items={
        'Get Help': 'https://github.com/YOUR_USERNAME/OmniGraph-RAG/issues',
        'Report a bug': "https://github.com/YOUR_USERNAME/OmniGraph-RAG/issues",
        'About': "# OmniGraph-RAG\nKnowledge Graph RAG System"
    }
)
```
