import streamlit as st
import os
import json
from pathlib import Path
from dotenv import load_dotenv
import sys

# Add src directory to path
sys.path.append(str(Path(__file__).parent))

from extractor import EntityExtractor
from graph_store import GraphStore
from vector_store import VectorStore

# Import for PDF processing
try:
    from pypdf import PdfReader
except ImportError:
    st.warning("pypdf not installed. PDF upload will not work.")
    PdfReader = None

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="OmniGraph-RAG",
    page_icon="🕸️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .sub-header {
        color: #64748b;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .stat-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .stat-number {
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .stat-label {
        font-size: 1rem;
        opacity: 0.9;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'graph_store' not in st.session_state:
    st.session_state.graph_store = None
if 'vector_store' not in st.session_state:
    st.session_state.vector_store = None
if 'extractor' not in st.session_state:
    st.session_state.extractor = None
if 'connected' not in st.session_state:
    st.session_state.connected = False


def initialize_services():
    """Initialize all backend services"""
    try:
        # Initialize extractor
        st.session_state.extractor = EntityExtractor()
        
        # Initialize vector store
        st.session_state.vector_store = VectorStore()
        
        # Initialize graph store
        st.session_state.graph_store = GraphStore()
        if st.session_state.graph_store.connect():
            st.session_state.connected = True
            return True
        return False
    except Exception as e:
        st.error(f"Initialization error: {e}")
        return False


def process_text(text: str, doc_id: str = None):
    """Process text through the RAG pipeline"""
    if not st.session_state.connected:
        st.error("Services not connected. Please check your configuration.")
        return
    
    # Split text into chunks (simple sentence splitting)
    chunks = [s.strip() for s in text.split('.') if s.strip()]
    
    # Extract entities and relationships
    with st.spinner("🧠 Extracting knowledge graph..."):
        extractions = []
        for chunk in chunks:
            if len(chunk) > 20:  # Skip very short chunks
                extraction = st.session_state.extractor.extract_relationships(chunk)
                if extraction.get('nodes') or extraction.get('edges'):
                    extractions.append(extraction)
                    st.session_state.graph_store.add_extraction_result(extraction)
    
    # Add to vector store
    with st.spinner("🔍 Creating embeddings..."):
        st.session_state.vector_store.add_documents(
            documents=chunks,
            ids=[f"{doc_id}_{i}" if doc_id else f"chunk_{i}" for i in range(len(chunks))]
        )
    
    return extractions


def query_rag(query: str):
    """Query the RAG system"""
    if not st.session_state.connected:
        st.error("Services not connected.")
        return None
    
    # Step 1: Vector search for relevant documents
    vector_results = st.session_state.vector_store.search(query, n_results=3)
    
    # Step 2: Extract entities from query
    query_extraction = st.session_state.extractor.extract_relationships(query)
    query_entities = [node.get('id', '') for node in query_extraction.get('nodes', [])]
    
    # Step 3: Graph traversal for multi-hop reasoning
    graph_context = []
    for entity in query_entities:
        neighbors = st.session_state.graph_store.query_neighborhood(entity, depth=2)
        graph_context.extend(neighbors)
    
    return {
        "vector_results": vector_results,
        "query_entities": query_entities,
        "graph_context": graph_context
    }


# Main UI
st.markdown('<div class="main-header">🕸️ OmniGraph-RAG</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Next-Generation Retrieval: Semantic Search + Knowledge Graph Reasoning</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Connection status
    if st.session_state.connected:
        st.success("✅ Connected to Neo4j")
    else:
        st.warning("⚠️ Not connected to Neo4j")
        if st.button("🔌 Connect Services"):
            with st.spinner("Connecting..."):
                if initialize_services():
                    st.success("Connected successfully!")
                    st.rerun()
                else:
                    st.error("Connection failed. Check your .env file and Neo4j installation.")
    
    st.divider()
    
    # System stats
    if st.session_state.connected:
        st.subheader("📊 System Stats")
        
        try:
            graph_stats = st.session_state.graph_store.get_statistics()
            vector_stats = st.session_state.vector_store.get_collection_stats()
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Graph Nodes", graph_stats['nodes'])
                st.metric("Relationships", graph_stats['relationships'])
            with col2:
                st.metric("Documents", vector_stats['document_count'])
        except Exception as e:
            st.error(f"Error fetching stats: {e}")
    
    st.divider()
    
    # Danger zone
    with st.expander("⚠️ Danger Zone"):
        if st.button("🗑️ Clear All Data", type="secondary"):
            if st.session_state.connected:
                st.session_state.graph_store.clear_graph()
                st.session_state.vector_store.delete_collection()
                st.session_state.vector_store = VectorStore()  # Recreate collection
                st.success("All data cleared!")
                st.rerun()

# Main content tabs
tab1, tab2, tab3, tab4 = st.tabs(["📄 Ingest Documents", "🔍 Query RAG", "🕸️ Explore Graph", "ℹ️ About"])

# Tab 1: Document Ingestion
with tab1:
    st.header("📄 Document Ingestion")
    st.markdown("Upload documents to build your knowledge graph and vector embeddings.")
    
    # Text input
    st.subheader("💬 Text Input")
    text_input = st.text_area(
        "Paste your text here:",
        height=200,
        placeholder="Enter text to analyze and extract knowledge from..."
    )
    
    if st.button("🚀 Process Text", type="primary"):
        if text_input.strip():
            with st.spinner("Processing..."):
                extractions = process_text(text_input, doc_id="manual_input")
                st.success(f"✅ Processed! Extracted {len(extractions)} knowledge chunks.")
                
                # Show extractions
                with st.expander("View Extractions"):
                    for i, ext in enumerate(extractions):
                        st.json(ext)
        else:
            st.warning("Please enter some text first.")
    
    st.divider()
    
    # File upload
    st.subheader("📁 File Upload")
    uploaded_file = st.file_uploader(
        "Upload a document (TXT or PDF):",
        type=['txt', 'pdf']
    )
    
    if uploaded_file:
        if st.button("📤 Process File", type="primary"):
            try:
                # Read file content
                if uploaded_file.type == "text/plain":
                    text = uploaded_file.read().decode('utf-8')
                elif uploaded_file.type == "application/pdf":
                    if PdfReader:
                        pdf_reader = PdfReader(uploaded_file)
                        text = ""
                        for page in pdf_reader.pages:
                            text += page.extract_text()
                    else:
                        st.error("PDF support not available. Install pypdf.")
                        text = None
                else:
                    st.error("Unsupported file type.")
                    text = None
                
                if text:
                    with st.spinner("Processing file..."):
                        extractions = process_text(text, doc_id=uploaded_file.name)
                        st.success(f"✅ File processed! Extracted {len(extractions)} knowledge chunks.")
            
            except Exception as e:
                st.error(f"Error processing file: {e}")

# Tab 2: Query Interface
with tab2:
    st.header("🔍 Query the RAG System")
    st.markdown("Ask questions and get answers powered by both semantic search and graph reasoning.")
    
    query_input = st.text_input(
        "Enter your question:",
        placeholder="e.g., How is Elon Musk connected to SpaceX?"
    )
    
    if st.button("🔎 Search", type="primary"):
        if query_input.strip() and st.session_state.connected:
            with st.spinner("Searching..."):
                results = query_rag(query_input)
                
                # Display results
                st.subheader("📊 Results")
                
                # Vector search results
                st.markdown("**🔍 Semantic Search Results:**")
                for i, doc in enumerate(results['vector_results']['documents'], 1):
                    with st.expander(f"Result {i} (Distance: {results['vector_results']['distances'][i-1]:.4f})"):
                        st.write(doc)
                
                # Graph context
                if results['graph_context']:
                    st.markdown("**🕸️ Graph Context (Related Entities):**")
                    for i, context in enumerate(results['graph_context'][:5], 1):
                        st.json(context['node'])
                
                # Query entities
                if results['query_entities']:
                    st.markdown(f"**🎯 Detected Entities:** {', '.join(results['query_entities'])}")
        
        elif not st.session_state.connected:
            st.error("Please connect services first (see sidebar).")
        else:
            st.warning("Please enter a question.")

# Tab 3: Graph Exploration
with tab3:
    st.header("🕸️ Explore the Knowledge Graph")
    st.markdown("Visualize and navigate the entity relationships.")
    
    if st.session_state.connected:
        # Entity search
        entity_search = st.text_input("Search for an entity:", placeholder="e.g., Elon Musk")
        
        if entity_search:
            results = st.session_state.graph_store.semantic_search(entity_search)
            
            if results:
                st.success(f"Found {len(results)} matching entities")
                for entity in results:
                    with st.expander(f"📍 {entity.get('id', 'Unknown')}"):
                        st.json(entity)
                        
                        # Get neighborhood
                        if st.button(f"View connections for {entity.get('id', 'Unknown')}", key=f"btn_{entity.get('id')}"):
                            neighbors = st.session_state.graph_store.query_neighborhood(entity['id'], depth=1)
                            st.write(f"**Connected nodes ({len(neighbors)}):**")
                            for neighbor in neighbors:
                                st.json(neighbor)
            else:
                st.info("No matching entities found.")
    else:
        st.warning("Connect to Neo4j first to explore the graph.")

# Tab 4: About
with tab4:
    st.header("ℹ️ About OmniGraph-RAG")
    
    st.markdown("""
    ## 🚀 What is OmniGraph-RAG?
    
    **OmniGraph-RAG** is a next-generation retrieval system that combines **Semantic Vector Search** 
    with **Knowledge Graph Reasoning**. By leveraging Groq-accelerated Llama 3 and Neo4j, it extracts 
    complex entity relationships from unstructured data to enable multi-hop logical inference.
    
    ### 🎯 Why is this better than standard RAG?
    
    **Traditional RAG:**
    - Vector search finds similar text chunks
    - May miss connections between entities
    - Limited to single-hop retrieval
    
    **OmniGraph-RAG:**
    - Maps the "web of knowledge" within documents
    - Connects disparate facts through graph traversal
    - Enables multi-hop reasoning (e.g., "How is X connected to Y?")
    - Combines semantic similarity with logical relationships
    
    ### 🛠️ Tech Stack (100% Free/Open-Source)
    
    - **LLM**: Groq Cloud API (Llama 3 70B) - Free tier
    - **Graph DB**: Neo4j Desktop (Free local instance)
    - **Vector DB**: ChromaDB (Open-source, local)
    - **Embeddings**: sentence-transformers/all-MiniLM-L6-v2 (Local CPU)
    - **Framework**: LangChain + Streamlit
    
    ### 📖 How to Use
    
    1. **Setup**: Configure your `.env` file with Groq API key and Neo4j credentials
    2. **Connect**: Click "Connect Services" in the sidebar
    3. **Ingest**: Upload documents or paste text in the "Ingest Documents" tab
    4. **Query**: Ask questions in the "Query RAG" tab
    5. **Explore**: Navigate the knowledge graph in the "Explore Graph" tab
    
    ### 🔗 Resources
    
    - [Groq Cloud API](https://console.groq.com/)
    - [Neo4j Desktop](https://neo4j.com/download/)
    - [ChromaDB Documentation](https://docs.trychroma.com/)
    
    ---
    
    **Built with ❤️ using free and open-source tools**
    """)

# Auto-initialize on first load
if not st.session_state.connected and 'initialized' not in st.session_state:
    st.session_state.initialized = True
    with st.spinner("Initializing services..."):
        initialize_services()
