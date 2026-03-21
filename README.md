# 🕸️ OmniGraph-RAG

**Next-Generation Retrieval: Semantic Vector Search + Knowledge Graph Reasoning**

OmniGraph-RAG is a powerful retrieval-augmented generation (RAG) system that combines semantic vector search with knowledge graph reasoning. By leveraging Groq-accelerated Llama 3 and Neo4j, it extracts complex entity relationships from unstructured data to enable multi-hop logical inference—all running on a 100% free/local-first tech stack.
Please Go through the porject once ! You will love this , recommended for juniors and devs 

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![Groq](https://img.shields.io/badge/LLM-Groq%20(Free)-green.svg)
![Neo4j](https://img.shields.io/badge/Graph%20DB-Neo4j-blue.svg)

## 🎯 Why OmniGraph-RAG?

### Traditional RAG Limitations:
- ❌ Vector search only finds similar text chunks
- ❌ May miss connections between entities
- ❌ Limited to single-hop retrieval
- ❌ No understanding of entity relationships

### OmniGraph-RAG Advantages:
- ✅ Maps the "web of knowledge" within your documents
- ✅ Connects disparate facts through graph traversal
- ✅ Enables multi-hop reasoning (e.g., "How is X connected to Y?")
- ✅ Combines semantic similarity with logical relationships
- ✅ 100% free and open-source stack

## 🏗️ Architecture

```
┌─────────────────┐
│   User Query    │
└────────┬────────┘
         │
         ├──────────────────┬─────────────────┐
         │                  │                 │
    ┌────▼─────┐     ┌─────▼──────┐   ┌─────▼──────┐
    │  Groq    │     │  ChromaDB  │   │   Neo4j    │
    │  LLM     │     │  (Vector)  │   │  (Graph)   │
    └────┬─────┘     └─────┬──────┘   └─────┬──────┘
         │                  │                 │
         │                  │                 │
    Extract              Semantic         Relationship
    Entities             Search           Traversal
         │                  │                 │
         └──────────────────┴─────────────────┘
                            │
                    ┌───────▼────────┐
                    │  Hybrid Answer │
                    │  with Context  │
                    └────────────────┘
```

## 🛠️ Tech Stack

All components are **100% free** and **open-source**:

| Component | Technology | Purpose |
|-----------|------------|---------|
| **LLM Orchestration** | LangChain | Workflow management |
| **Inference Engine** | Groq Cloud API (Llama 3 70B) | Fast, free LLM inference |
| **Graph Database** | Neo4j Desktop | Entity relationship storage |
| **Vector Database** | ChromaDB | Semantic similarity search |
| **Embeddings** | sentence-transformers | Local, free embeddings |
| **UI Framework** | Streamlit | Interactive web interface |

## 📋 Prerequisites

- Python 3.8 or higher
- Neo4j Desktop (free download)
- Groq API key (free tier)
- 4GB+ RAM recommended

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/OmniGraph-RAG.git
cd OmniGraph-RAG
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Neo4j Desktop

1. Download [Neo4j Desktop](https://neo4j.com/download/)
2. Create a new project and database
3. Start the database
4. Note your credentials (default: `neo4j` / your-password)

### 4. Get Groq API Key

1. Visit [Groq Console](https://console.groq.com/)
2. Sign up for free
3. Generate an API key

### 5. Configure Environment

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```env
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here

# Neo4j Configuration
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_neo4j_password_here

# ChromaDB Configuration (Local)
CHROMA_PERSIST_DIRECTORY=./chroma_db
```

### 6. Run the Application

```bash
streamlit run src/app.py
```

The application will open in your browser at `http://localhost:8501`

## 📖 Usage Guide

### Ingesting Documents

1. Navigate to the **"Ingest Documents"** tab
2. Either:
   - Paste text directly into the text area
   - Upload a TXT or PDF file
3. Click **"Process"**
4. The system will:
   - Extract entities and relationships using Groq LLM
   - Build a knowledge graph in Neo4j
   - Create vector embeddings in ChromaDB

### Querying the System

1. Go to the **"Query RAG"** tab
2. Enter your question (e.g., "How is Elon Musk connected to SpaceX?")
3. Click **"Search"**
4. View results from:
   - **Semantic Search**: Similar document chunks
   - **Graph Context**: Related entities and relationships
   - **Detected Entities**: Entities found in your query

### Exploring the Graph

1. Visit the **"Explore Graph"** tab
2. Search for entities by name
3. View connections and relationships
4. Navigate the knowledge graph visually

## 🎨 Example Use Case

**Input Document:**
```
Elon Musk founded SpaceX in 2002 to revolutionize space travel. 
He also serves as CEO of Tesla, the electric vehicle manufacturer 
based in Austin, Texas. SpaceX successfully launched the Falcon 
Heavy rocket in 2018.
```

**Knowledge Graph Created:**
```
(Elon Musk:PERSON) -[FOUNDED {year: 2002}]-> (SpaceX:ORGANIZATION)
(Elon Musk:PERSON) -[CEO_OF]-> (Tesla:ORGANIZATION)
(Tesla:ORGANIZATION) -[LOCATED_IN]-> (Austin:LOCATION)
(SpaceX:ORGANIZATION) -[LAUNCHED {year: 2018}]-> (Falcon Heavy:PRODUCT)
```

**Query:** "How is the founder of SpaceX connected to Tesla?"

**OmniGraph Answer:**
- Finds "Elon Musk" as founder of SpaceX via graph traversal
- Discovers "Elon Musk" is CEO of Tesla
- Returns full context with both relationships

## 🔧 Advanced Configuration

### Using Ollama (Local) Instead of Groq

1. Install [Ollama](https://ollama.ai/)
2. Pull Llama 3:
   ```bash
   ollama pull llama3
   ```
3. Modify `src/extractor.py` to use Ollama:
   ```python
   from langchain_community.llms import Ollama
   llm = Ollama(model="llama3")
   ```

### Customizing Graph Schema

Edit the extraction prompt in `src/extractor.py` to define custom entity types and relationships.

### Scaling Up

For large document collections:
- Use batch processing in `extractor.py`
- Implement chunking strategies
- Consider Neo4j Enterprise for production

## 📁 Project Structure

```
OmniGraph-RAG/
├── data/                    # Your documents (PDF/TXT)
├── src/
│   ├── extractor.py         # LLM entity extraction logic
│   ├── graph_store.py       # Neo4j interface
│   ├── vector_store.py      # ChromaDB interface
│   └── app.py              # Streamlit UI
├── chroma_db/              # ChromaDB persistence (auto-created)
├── requirements.txt        # Python dependencies
├── .env.example           # Environment template
└── README.md              # This file
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Groq](https://groq.com/) for blazing-fast free inference
- [Neo4j](https://neo4j.com/) for graph database technology
- [ChromaDB](https://www.trychroma.com/) for vector embeddings
- [LangChain](https://www.langchain.com/) for LLM orchestration
- [Streamlit](https://streamlit.io/) for rapid UI development

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Built with ❤️ using 100% free and open-source tools**
