# 🔧 Troubleshooting Guide

This guide helps you resolve common issues with OmniGraph-RAG.

## Table of Contents
- [Installation Issues](#installation-issues)
- [Connection Issues](#connection-issues)
- [API Issues](#api-issues)
- [Performance Issues](#performance-issues)
- [Data Issues](#data-issues)

---

## Installation Issues

### Problem: `pip install` fails

**Symptoms:**
```
ERROR: Could not find a version that satisfies the requirement...
```

**Solutions:**
1. Update pip:
   ```bash
   pip install --upgrade pip
   ```

2. Try installing with specific versions:
   ```bash
   pip install langchain==0.1.0
   ```

3. Use Python 3.8 or higher:
   ```bash
   python --version
   ```

---

### Problem: ChromaDB installation fails

**Symptoms:**
```
ERROR: Failed building wheel for chroma-hnswlib
```

**Solutions:**
1. Install build tools:
   
   **macOS:**
   ```bash
   xcode-select --install
   ```
   
   **Ubuntu/Debian:**
   ```bash
   sudo apt-get install python3-dev build-essential
   ```
   
   **Windows:**
   - Install Visual Studio Build Tools
   - Or use `conda install -c conda-forge chromadb`

---

## Connection Issues

### Problem: Cannot connect to Neo4j

**Symptoms:**
```
❌ Failed to connect to Neo4j: ServiceUnavailable
```

**Solutions:**

1. **Check if Neo4j is running:**
   - Open Neo4j Desktop
   - Ensure your database is started (green play button)

2. **Verify credentials:**
   - Check `.env` file has correct password
   - Default username is `neo4j`
   - Password is what you set when creating the database

3. **Check URI:**
   ```env
   NEO4J_URI=bolt://localhost:7687  # Default
   ```

4. **Test connection manually:**
   ```python
   from neo4j import GraphDatabase
   
   driver = GraphDatabase.driver(
       "bolt://localhost:7687",
       auth=("neo4j", "your_password")
   )
   
   with driver.session() as session:
       result = session.run("RETURN 1")
       print(result.single()[0])
   ```

5. **Firewall issues:**
   - Ensure port 7687 is not blocked
   - Check firewall settings

---

### Problem: Groq API connection fails

**Symptoms:**
```
❌ Groq API test failed: Invalid API key
```

**Solutions:**

1. **Verify API key:**
   - Log in to https://console.groq.com/
   - Generate a new API key
   - Copy it exactly (no spaces)

2. **Check .env file:**
   ```env
   GROQ_API_KEY=gsk_your_actual_key_here
   ```

3. **Test API key:**
   ```python
   import os
   from langchain_groq import ChatGroq
   
   llm = ChatGroq(
       groq_api_key="your_api_key",
       model_name="llama3-70b-8192"
   )
   
   response = llm.invoke("Hello!")
   print(response.content)
   ```

4. **Check rate limits:**
   - Free tier has limits
   - Wait a few minutes and try again

---

## API Issues

### Problem: Groq API rate limit exceeded

**Symptoms:**
```
Rate limit exceeded. Please try again later.
```

**Solutions:**

1. **Wait and retry:**
   - Free tier resets periodically
   - Implement exponential backoff

2. **Use Ollama instead:**
   ```bash
   # Install Ollama
   curl https://ollama.ai/install.sh | sh
   
   # Pull Llama 3
   ollama pull llama3
   ```
   
   Modify `src/extractor.py`:
   ```python
   from langchain_community.llms import Ollama
   
   self.llm = Ollama(model="llama3")
   ```

---

### Problem: Slow extraction speed

**Symptoms:**
- Processing takes very long
- Application becomes unresponsive

**Solutions:**

1. **Use smaller text chunks:**
   ```python
   # In app.py, reduce chunk size
   chunks = text[:500]  # Process only first 500 chars for testing
   ```

2. **Reduce model temperature:**
   ```python
   # In extractor.py
   ChatGroq(temperature=0)  # Already optimal
   ```

3. **Switch to faster model:**
   ```python
   model_name="llama3-8b-8192"  # Faster but less accurate
   ```

---

## Performance Issues

### Problem: High memory usage

**Symptoms:**
- System becomes slow
- Out of memory errors

**Solutions:**

1. **Clear ChromaDB:**
   ```python
   from vector_store import VectorStore
   vs = VectorStore()
   vs.delete_collection()
   ```

2. **Reduce embedding batch size:**
   ```python
   # Process in smaller batches
   for i in range(0, len(documents), 10):
       batch = documents[i:i+10]
       vector_store.add_documents(batch)
   ```

3. **Use lighter embedding model:**
   ```python
   # In vector_store.py
   self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
   ```

---

### Problem: ChromaDB persistence errors

**Symptoms:**
```
Error: Unable to persist collection
```

**Solutions:**

1. **Check directory permissions:**
   ```bash
   chmod -R 755 chroma_db/
   ```

2. **Delete and recreate:**
   ```bash
   rm -rf chroma_db/
   mkdir chroma_db
   ```

3. **Use different directory:**
   ```env
   # In .env
   CHROMA_PERSIST_DIRECTORY=./data/chroma
   ```

---

## Data Issues

### Problem: No entities extracted

**Symptoms:**
- Graph shows 0 nodes
- Extraction returns empty results

**Solutions:**

1. **Check text quality:**
   - Ensure text is not too short
   - Verify text is in English
   - Remove special characters

2. **Test extraction manually:**
   ```python
   from src.extractor import EntityExtractor
   
   extractor = EntityExtractor()
   result = extractor.extract_relationships(
       "Apple was founded by Steve Jobs in 1976."
   )
   print(result)
   ```

3. **Improve prompt:**
   Edit `src/extractor.py` to give more specific instructions

---

### Problem: Incorrect entity relationships

**Symptoms:**
- Wrong connections in graph
- Irrelevant results

**Solutions:**

1. **Improve extraction prompt:**
   ```python
   # In extractor.py, make prompt more specific
   prompt = f"""
   Extract ONLY factual entities and relationships.
   Focus on: People, Organizations, Products, Locations, Dates
   
   Text: {text}
   """
   ```

2. **Add validation:**
   ```python
   # Validate extracted data before adding to graph
   def validate_extraction(result):
       if not result.get('nodes'):
           return False
       if not result.get('edges'):
           return False
       return True
   ```

---

## Environment Issues

### Problem: .env file not loading

**Symptoms:**
```
KeyError: 'GROQ_API_KEY'
```

**Solutions:**

1. **Check file location:**
   ```bash
   ls -la .env  # Should be in project root
   ```

2. **Check file format:**
   ```env
   GROQ_API_KEY=value  # No quotes, no spaces around =
   ```

3. **Reload environment:**
   ```python
   from dotenv import load_dotenv
   load_dotenv(override=True)
   ```

---

## Streamlit Issues

### Problem: Streamlit won't start

**Symptoms:**
```
streamlit: command not found
```

**Solutions:**

1. **Ensure virtual environment is activated:**
   ```bash
   source venv/bin/activate
   ```

2. **Reinstall Streamlit:**
   ```bash
   pip install --upgrade streamlit
   ```

3. **Check Python path:**
   ```bash
   which python
   which streamlit
   ```

---

### Problem: Streamlit page won't refresh

**Symptoms:**
- Changes not showing
- Old data displayed

**Solutions:**

1. **Force refresh:**
   - Press `Ctrl + R` (or `Cmd + R` on Mac)
   - Click "Always rerun" in Streamlit

2. **Clear cache:**
   ```python
   # In app.py, add:
   st.cache_data.clear()
   ```

3. **Restart Streamlit:**
   - Stop the server (Ctrl + C)
   - Run `streamlit run src/app.py` again

---

## Getting More Help

If you're still experiencing issues:

1. **Check the logs:**
   - Look for error messages in the terminal
   - Check Streamlit's error display

2. **Run the test script:**
   ```bash
   python test_setup.py
   ```

3. **Search existing issues:**
   - Check GitHub Issues for similar problems
   - Look for solutions in closed issues

4. **Create a new issue:**
   - Provide detailed error messages
   - Include your environment (OS, Python version)
   - Share relevant code snippets
   - Describe steps to reproduce

---

## Common Error Messages

| Error | Meaning | Solution |
|-------|---------|----------|
| `ServiceUnavailable` | Can't connect to Neo4j | Start Neo4j Desktop |
| `401 Unauthorized` | Invalid API key | Check Groq API key |
| `ModuleNotFoundError` | Missing package | Run `pip install -r requirements.txt` |
| `JSONDecodeError` | Invalid JSON response | Check LLM output format |
| `ConnectionError` | Network issue | Check internet connection |

---

**Still stuck? Open an issue on GitHub with the error details!**
