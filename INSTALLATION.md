# 📥 Complete Installation Guide

This guide provides detailed instructions for installing and configuring OmniGraph-RAG on different operating systems.

## Table of Contents
- [System Requirements](#system-requirements)
- [Installation by OS](#installation-by-os)
- [Configuration](#configuration)
- [Verification](#verification)
- [Common Issues](#common-issues)

---

## System Requirements

### Minimum Requirements
- **OS**: Windows 10+, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **Python**: 3.8 or higher
- **RAM**: 4GB available
- **Storage**: 2GB free space
- **Network**: Internet connection (for initial setup)

### Recommended Requirements
- **RAM**: 8GB or more
- **Storage**: 5GB free space
- **CPU**: Multi-core processor

---

## Installation by OS

### 🐧 Linux (Ubuntu/Debian)

#### Step 1: Install Python and Dependencies

```bash
# Update package list
sudo apt update

# Install Python 3 and pip
sudo apt install python3 python3-pip python3-venv

# Install build tools (required for some packages)
sudo apt install build-essential python3-dev

# Verify Python version
python3 --version  # Should be 3.8+
```

#### Step 2: Install Neo4j Desktop

```bash
# Download Neo4j Desktop
wget -O neo4j-desktop.AppImage https://neo4j.com/download-thanks-desktop/?edition=desktop&flavour=unix&release=latest

# Make it executable
chmod +x neo4j-desktop.AppImage

# Run Neo4j Desktop
./neo4j-desktop.AppImage
```

Alternatively, use Docker:
```bash
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/your_password \
  neo4j:latest
```

#### Step 3: Clone and Setup Project

```bash
# Clone repository
git clone https://github.com/yourusername/OmniGraph-RAG.git
cd OmniGraph-RAG

# Run setup script
chmod +x setup.sh
./setup.sh
```

---

### 🍎 macOS

#### Step 1: Install Homebrew (if not installed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

#### Step 2: Install Python

```bash
# Install Python 3
brew install python@3.11

# Verify installation
python3 --version
```

#### Step 3: Install Neo4j Desktop

```bash
# Download from the website
# Visit: https://neo4j.com/download/

# Or use Homebrew
brew install --cask neo4j

# Start Neo4j
open -a Neo4j
```

#### Step 4: Clone and Setup Project

```bash
# Clone repository
git clone https://github.com/yourusername/OmniGraph-RAG.git
cd OmniGraph-RAG

# Run setup script
chmod +x setup.sh
./setup.sh
```

---

### 🪟 Windows

#### Step 1: Install Python

1. Download Python from https://www.python.org/downloads/
2. Run installer
3. ✅ **Important**: Check "Add Python to PATH"
4. Click "Install Now"

Verify installation:
```powershell
python --version
```

#### Step 2: Install Neo4j Desktop

1. Download from https://neo4j.com/download/
2. Run the installer (`.exe` file)
3. Follow installation wizard
4. Launch Neo4j Desktop

#### Step 3: Clone and Setup Project

```powershell
# Clone repository
git clone https://github.com/yourusername/OmniGraph-RAG.git
cd OmniGraph-RAG

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### Step 4: Configure Environment

```powershell
# Copy .env.example to .env
copy .env.example .env

# Edit .env with Notepad
notepad .env
```

---

## Configuration

### 1. Neo4j Setup

1. **Open Neo4j Desktop**
2. **Create a New Project**:
   - Click "+ New" in the Projects panel
   - Name it "OmniGraph-RAG"

3. **Add a Database**:
   - Click "+ Add" → "Local DBMS"
   - Name: "omnigraph-db"
   - Password: Choose a strong password
   - Version: Use latest stable (5.x)

4. **Start the Database**:
   - Click the green "Start" button
   - Wait for status to show "Active"

5. **Note Connection Details**:
   - URI: `bolt://localhost:7687`
   - Username: `neo4j`
   - Password: [your chosen password]

### 2. Groq API Key

1. **Create Account**:
   - Visit https://console.groq.com/
   - Sign up with email or Google
   - Verify your email

2. **Generate API Key**:
   - Go to "API Keys" section
   - Click "Create API Key"
   - Copy the key (starts with `gsk_`)
   - ⚠️ Save it securely - you won't see it again!

### 3. Environment Configuration

Edit your `.env` file:

```env
# Groq API Configuration
GROQ_API_KEY=gsk_your_actual_groq_api_key_here

# Neo4j Configuration
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_chosen_neo4j_password

# ChromaDB Configuration
CHROMA_PERSIST_DIRECTORY=./chroma_db
```

**Important Notes**:
- No quotes around values
- No spaces around `=`
- Replace placeholder values with your actual credentials

---

## Verification

### Run System Tests

```bash
# Activate virtual environment (if not already active)
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Run test suite
python test_setup.py
```

### Expected Output:

```
🧪 Testing imports...
  ✅ langchain
  ✅ langchain_groq
  ✅ neo4j
  ✅ chromadb
  ✅ sentence_transformers
  ✅ streamlit
  ✅ python-dotenv

✅ All imports successful!

🧪 Testing .env configuration...
  ✅ GROQ_API_KEY configured
  ✅ NEO4J_URI configured
  ✅ NEO4J_USER configured
  ✅ NEO4J_PASSWORD configured

✅ Environment configuration complete!

...

6/6 tests passed

🎉 All systems ready! You can now run:
   streamlit run src/app.py
```

### Launch the Application

```bash
streamlit run src/app.py
```

The application should open in your browser at `http://localhost:8501`

---

## Common Issues

### Issue: Python not found

**Windows:**
```powershell
# Add Python to PATH manually
# Search for "Environment Variables" in Windows
# Add Python installation directory to PATH
```

**Linux/Mac:**
```bash
# Use python3 explicitly
python3 --version
pip3 install -r requirements.txt
```

---

### Issue: pip install fails

**Solution 1: Upgrade pip**
```bash
python -m pip install --upgrade pip
```

**Solution 2: Use --user flag**
```bash
pip install --user -r requirements.txt
```

**Solution 3: Install build tools**
```bash
# Ubuntu/Debian
sudo apt install build-essential python3-dev

# macOS
xcode-select --install
```

---

### Issue: Neo4j won't start

**Check Port Availability:**
```bash
# Linux/Mac
lsof -i :7687

# Windows
netstat -ano | findstr :7687
```

**Solution:**
- Stop any other Neo4j instances
- Change Neo4j port in Desktop settings
- Update `.env` with new port

---

### Issue: Cannot connect to Neo4j

**Checklist:**
- [ ] Neo4j Desktop is running
- [ ] Database shows "Active" status
- [ ] Password in `.env` matches Neo4j password
- [ ] No firewall blocking port 7687

**Test Connection:**
```python
from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "your_password")
)

with driver.session() as session:
    result = session.run("RETURN 'Hello, Neo4j!' as message")
    print(result.single()["message"])

driver.close()
```

---

### Issue: Groq API errors

**Check API Key:**
```bash
# Print first few characters of API key
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('GROQ_API_KEY')[:10])"
```

**Common Errors:**
- `401 Unauthorized` → Invalid API key
- `429 Too Many Requests` → Rate limit exceeded
- `503 Service Unavailable` → Groq service issue

---

### Issue: ChromaDB errors

**Clear and Recreate:**
```bash
rm -rf chroma_db/
mkdir chroma_db
```

**Permissions:**
```bash
chmod -R 755 chroma_db/
```

---

## Advanced Installation Options

### Using Docker (All Platforms)

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "src/app.py"]
```

```bash
# Build and run
docker build -t omnigraph-rag .
docker run -p 8501:8501 omnigraph-rag
```

### Using Conda

```bash
# Create environment
conda create -n omnigraph python=3.11

# Activate environment
conda activate omnigraph

# Install dependencies
conda install -c conda-forge langchain chromadb streamlit
pip install langchain-groq neo4j python-dotenv
```

---

## Next Steps

After successful installation:

1. ✅ Read [QUICKSTART.md](QUICKSTART.md) for first use
2. ✅ Try the sample data in `data/sample_data.txt`
3. ✅ Explore the UI tabs
4. ✅ Upload your own documents

---

## Getting Help

If you encounter issues not covered here:

1. Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
2. Search [GitHub Issues](https://github.com/yourusername/OmniGraph-RAG/issues)
3. Create a new issue with:
   - Your OS and Python version
   - Error messages (full traceback)
   - Steps to reproduce

---

**Installation complete! Happy knowledge graphing! 🎉**
