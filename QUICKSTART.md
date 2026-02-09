# 🚀 Quick Start Guide

Get OmniGraph-RAG running in 5 minutes!

## Prerequisites Checklist

- [ ] Python 3.8+ installed
- [ ] 4GB+ RAM available
- [ ] Internet connection (for initial setup)

## Step-by-Step Setup

### 1️⃣ Get Groq API Key (2 minutes)

1. Go to https://console.groq.com/
2. Sign up (it's free!)
3. Click "Create API Key"
4. Copy the key (starts with `gsk_`)

### 2️⃣ Install Neo4j Desktop (3 minutes)

1. Download from https://neo4j.com/download/
2. Install and open Neo4j Desktop
3. Create a new project (click "+ New")
4. Add a database (click "+ Add" → "Local DBMS")
5. Set a password (remember it!)
6. Click "Start" (green play button)

### 3️⃣ Clone and Setup Project (2 minutes)

```bash
# Clone the repository
git clone https://github.com/yourusername/OmniGraph-RAG.git
cd OmniGraph-RAG

# Run the setup script (Linux/Mac)
chmod +x setup.sh
./setup.sh

# OR manually (Windows/all platforms)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4️⃣ Configure Environment (1 minute)

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your favorite editor
nano .env  # or vim, code, notepad, etc.
```

Add your credentials:
```env
GROQ_API_KEY=gsk_your_actual_api_key_here
NEO4J_PASSWORD=your_neo4j_password_here
```

### 5️⃣ Test Everything (1 minute)

```bash
python test_setup.py
```

You should see:
```
✅ All imports successful!
✅ Environment configuration complete!
✅ All custom modules loaded!
✅ ChromaDB is ready!
✅ Neo4j is ready!
✅ LLM extraction is ready!
```

### 6️⃣ Launch the App! 🎉

```bash
streamlit run src/app.py
```

The app will open in your browser at `http://localhost:8501`

## First Use Tutorial

### Load Sample Data

1. Go to "📄 Ingest Documents" tab
2. Open `data/sample_data.txt` in a text editor
3. Copy the content
4. Paste into the text area
5. Click "🚀 Process Text"
6. Wait ~30 seconds for processing

### Try a Query

1. Go to "🔍 Query RAG" tab
2. Enter: "How is Elon Musk connected to SpaceX?"
3. Click "🔎 Search"
4. See both vector search results AND graph connections!

### Explore the Graph

1. Go to "🕸️ Explore Graph" tab
2. Search for "Elon Musk"
3. Click "View connections"
4. See all related entities!

## Common First-Time Issues

### "Cannot connect to Neo4j"
→ Make sure Neo4j Desktop is running (green play button)

### "Invalid API key"
→ Double-check your Groq API key in `.env`

### "Module not found"
→ Activate virtual environment: `source venv/bin/activate`

## Next Steps

- [ ] Upload your own documents (PDF or TXT)
- [ ] Experiment with different queries
- [ ] Explore the knowledge graph
- [ ] Read the full README for advanced features

## Need Help?

- 📖 Read [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- 🐛 Report issues on GitHub
- 💬 Check existing issues for solutions

---

**Welcome to OmniGraph-RAG! Happy exploring! 🕸️**
