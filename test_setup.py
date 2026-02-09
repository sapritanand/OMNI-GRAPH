"""
Test script for OmniGraph-RAG
Run this to verify your setup is working correctly
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / 'src'))

def test_imports():
    """Test if all required packages can be imported"""
    print("🧪 Testing imports...")
    
    try:
        import langchain
        print("  ✅ langchain")
    except ImportError as e:
        print(f"  ❌ langchain: {e}")
        return False
    
    try:
        import langchain_groq
        print("  ✅ langchain_groq")
    except ImportError as e:
        print(f"  ❌ langchain_groq: {e}")
        return False
    
    try:
        import neo4j
        print("  ✅ neo4j")
    except ImportError as e:
        print(f"  ❌ neo4j: {e}")
        return False
    
    try:
        import chromadb
        print("  ✅ chromadb")
    except ImportError as e:
        print(f"  ❌ chromadb: {e}")
        return False
    
    try:
        import sentence_transformers
        print("  ✅ sentence_transformers")
    except ImportError as e:
        print(f"  ❌ sentence_transformers: {e}")
        return False
    
    try:
        import streamlit
        print("  ✅ streamlit")
    except ImportError as e:
        print(f"  ❌ streamlit: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("  ✅ python-dotenv")
    except ImportError as e:
        print(f"  ❌ python-dotenv: {e}")
        return False
    
    print("\n✅ All imports successful!\n")
    return True


def test_env_file():
    """Check if .env file exists and has required keys"""
    print("🧪 Testing .env configuration...")
    
    if not os.path.exists('.env'):
        print("  ❌ .env file not found")
        print("  💡 Copy .env.example to .env and fill in your credentials")
        return False
    
    from dotenv import load_dotenv
    load_dotenv()
    
    required_keys = ['GROQ_API_KEY', 'NEO4J_URI', 'NEO4J_USER', 'NEO4J_PASSWORD']
    missing_keys = []
    
    for key in required_keys:
        value = os.getenv(key)
        if not value or value == f'your_{key.lower()}_here':
            missing_keys.append(key)
            print(f"  ⚠️  {key} not configured")
        else:
            print(f"  ✅ {key} configured")
    
    if missing_keys:
        print(f"\n  ❌ Please configure these keys in .env: {', '.join(missing_keys)}\n")
        return False
    
    print("\n✅ Environment configuration complete!\n")
    return True


def test_modules():
    """Test if custom modules can be imported"""
    print("🧪 Testing custom modules...")
    
    try:
        from extractor import EntityExtractor
        print("  ✅ extractor.py")
    except Exception as e:
        print(f"  ❌ extractor.py: {e}")
        return False
    
    try:
        from graph_store import GraphStore
        print("  ✅ graph_store.py")
    except Exception as e:
        print(f"  ❌ graph_store.py: {e}")
        return False
    
    try:
        from vector_store import VectorStore
        print("  ✅ vector_store.py")
    except Exception as e:
        print(f"  ❌ vector_store.py: {e}")
        return False
    
    print("\n✅ All custom modules loaded!\n")
    return True


def test_neo4j_connection():
    """Test connection to Neo4j"""
    print("🧪 Testing Neo4j connection...")
    
    from graph_store import GraphStore
    
    graph = GraphStore()
    if graph.connect():
        print("  ✅ Successfully connected to Neo4j")
        graph.close()
        print("\n✅ Neo4j is ready!\n")
        return True
    else:
        print("  ❌ Could not connect to Neo4j")
        print("  💡 Make sure Neo4j Desktop is running and credentials are correct\n")
        return False


def test_vector_store():
    """Test ChromaDB vector store"""
    print("🧪 Testing ChromaDB...")
    
    try:
        from vector_store import VectorStore
        
        # Create a test collection
        vector_store = VectorStore(collection_name="test_collection")
        
        # Add a test document
        vector_store.add_documents(
            documents=["This is a test document"],
            ids=["test_1"]
        )
        
        # Search
        results = vector_store.search("test", n_results=1)
        
        # Cleanup
        vector_store.delete_collection()
        
        print("  ✅ ChromaDB working correctly")
        print("\n✅ Vector store is ready!\n")
        return True
    
    except Exception as e:
        print(f"  ❌ ChromaDB test failed: {e}\n")
        return False


def test_groq_api():
    """Test Groq API connection"""
    print("🧪 Testing Groq API...")
    
    try:
        from extractor import EntityExtractor
        
        extractor = EntityExtractor()
        
        # Simple test
        result = extractor.extract_relationships("Apple was founded by Steve Jobs.")
        
        if result and ('nodes' in result or 'edges' in result):
            print("  ✅ Groq API working correctly")
            print("\n✅ LLM extraction is ready!\n")
            return True
        else:
            print("  ⚠️  Groq API responded but extraction may need tuning\n")
            return True
    
    except Exception as e:
        print(f"  ❌ Groq API test failed: {e}")
        print("  💡 Check your GROQ_API_KEY in .env\n")
        return False


def main():
    """Run all tests"""
    print("\n" + "="*50)
    print("🕸️  OmniGraph-RAG System Test")
    print("="*50 + "\n")
    
    tests = [
        ("Package Imports", test_imports),
        ("Environment Configuration", test_env_file),
        ("Custom Modules", test_modules),
        ("ChromaDB Vector Store", test_vector_store),
        ("Neo4j Graph Database", test_neo4j_connection),
        ("Groq API", test_groq_api),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with error: {e}\n")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*50)
    print("📊 Test Summary")
    print("="*50 + "\n")
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"\n{passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All systems ready! You can now run:")
        print("   streamlit run src/app.py\n")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above before running the app.\n")


if __name__ == "__main__":
    main()
