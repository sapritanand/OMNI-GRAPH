import os
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()


class VectorStore:
    """
    Manages the ChromaDB vector database for semantic search.
    Uses local sentence-transformers for free embeddings.
    """
    
    def __init__(self, collection_name: str = "omnigraph_docs"):
        self.persist_directory = os.getenv("CHROMA_PERSIST_DIRECTORY", "./chroma_db")
        self.collection_name = collection_name
        
        # Initialize ChromaDB client (persistent local storage)
        self.client = chromadb.PersistentClient(path=self.persist_directory)
        
        # Load the embedding model (runs locally on CPU)
        print("Loading embedding model...")
        self.embedding_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        print("✅ Embedding model loaded")
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"description": "OmniGraph-RAG document embeddings"}
        )
    
    def _generate_embedding(self, text: str):
        """Generate embedding vector for a text string"""
        return self.embedding_model.encode(text).tolist()
    
    def add_documents(self, documents: list, metadatas: list = None, ids: list = None):
        """
        Add documents to the vector store.
        
        Args:
            documents: List of text strings to embed and store
            metadatas: List of metadata dicts for each document
            ids: List of unique IDs for each document
        """
        if metadatas is None:
            metadatas = [{} for _ in documents]
        
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(documents))]
        
        # Generate embeddings
        print(f"Generating embeddings for {len(documents)} documents...")
        embeddings = [self._generate_embedding(doc) for doc in documents]
        
        # Add to collection
        self.collection.add(
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        print(f"✅ Added {len(documents)} documents to vector store")
    
    def search(self, query: str, n_results: int = 5):
        """
        Semantic search for similar documents.
        
        Args:
            query: The search query text
            n_results: Number of results to return
            
        Returns:
            Dictionary with matching documents and metadata
        """
        query_embedding = self._generate_embedding(query)
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        return {
            "documents": results["documents"][0] if results["documents"] else [],
            "metadatas": results["metadatas"][0] if results["metadatas"] else [],
            "distances": results["distances"][0] if results["distances"] else [],
            "ids": results["ids"][0] if results["ids"] else []
        }
    
    def delete_collection(self):
        """Delete the entire collection"""
        self.client.delete_collection(name=self.collection_name)
        print(f"Collection '{self.collection_name}' deleted")
    
    def get_collection_stats(self):
        """Get statistics about the collection"""
        count = self.collection.count()
        return {
            "collection_name": self.collection_name,
            "document_count": count,
            "persist_directory": self.persist_directory
        }
    
    def hybrid_search(self, query: str, graph_entities: list = None, n_results: int = 5):
        """
        Perform hybrid search: vector similarity + graph context.
        
        Args:
            query: Search query
            graph_entities: List of entity names from graph to filter by
            n_results: Number of results
            
        Returns:
            Search results with graph-aware filtering
        """
        # First, do semantic search
        results = self.search(query, n_results=n_results * 2)  # Get more initially
        
        # If we have graph entities, re-rank based on entity presence
        if graph_entities:
            scored_results = []
            for i, doc in enumerate(results["documents"]):
                # Count how many graph entities appear in this document
                entity_score = sum(1 for entity in graph_entities if entity.lower() in doc.lower())
                
                scored_results.append({
                    "document": doc,
                    "metadata": results["metadatas"][i],
                    "distance": results["distances"][i],
                    "entity_score": entity_score,
                    "id": results["ids"][i]
                })
            
            # Sort by entity score first, then by distance
            scored_results.sort(key=lambda x: (-x["entity_score"], x["distance"]))
            
            # Return top N
            return {
                "documents": [r["document"] for r in scored_results[:n_results]],
                "metadatas": [r["metadata"] for r in scored_results[:n_results]],
                "distances": [r["distance"] for r in scored_results[:n_results]],
                "entity_scores": [r["entity_score"] for r in scored_results[:n_results]],
                "ids": [r["id"] for r in scored_results[:n_results]]
            }
        
        return results


# Example usage
if __name__ == "__main__":
    vector_store = VectorStore()
    
    # Test: Add some sample documents
    sample_docs = [
        "Elon Musk founded SpaceX in 2002 to revolutionize space travel.",
        "Tesla is an electric vehicle manufacturer based in Austin, Texas.",
        "SpaceX successfully launched the Falcon Heavy rocket in 2018.",
        "The Starship spacecraft is designed for missions to Mars."
    ]
    
    vector_store.add_documents(
        documents=sample_docs,
        ids=[f"test_doc_{i}" for i in range(len(sample_docs))]
    )
    
    # Test search
    results = vector_store.search("Who founded SpaceX?", n_results=2)
    print("\nSearch Results:")
    for i, doc in enumerate(results["documents"]):
        print(f"{i+1}. {doc}")
    
    # Get stats
    stats = vector_store.get_collection_stats()
    print(f"\nCollection Stats: {stats}")
