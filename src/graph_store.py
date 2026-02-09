import os
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()


class GraphStore:
    """
    Manages the Neo4j Knowledge Graph database.
    Handles creating nodes, relationships, and querying the graph.
    """
    
    def __init__(self):
        self.uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.user = os.getenv("NEO4J_USER", "neo4j")
        self.password = os.getenv("NEO4J_PASSWORD", "password")
        self.driver = None
        
    def connect(self):
        """Establish connection to Neo4j database"""
        try:
            self.driver = GraphDatabase.driver(
                self.uri, 
                auth=(self.user, self.password)
            )
            # Test connection
            with self.driver.session() as session:
                session.run("RETURN 1")
            print("✅ Connected to Neo4j successfully")
            return True
        except Exception as e:
            print(f"❌ Failed to connect to Neo4j: {e}")
            return False
    
    def close(self):
        """Close the database connection"""
        if self.driver:
            self.driver.close()
            print("Connection closed")
    
    def clear_graph(self):
        """Clear all nodes and relationships (use with caution!)"""
        with self.driver.session() as session:
            session.run("MATCH (n) DETACH DELETE n")
            print("Graph cleared")
    
    def create_node(self, node_id: str, node_type: str = "Entity", properties: dict = None):
        """
        Create a single node in the graph.
        
        Args:
            node_id: Unique identifier for the node
            node_type: Label/type of the node
            properties: Additional properties to attach to the node
        """
        if properties is None:
            properties = {}
        
        query = f"""
        MERGE (n:{node_type} {{id: $node_id}})
        SET n += $properties
        RETURN n
        """
        
        with self.driver.session() as session:
            session.run(query, node_id=node_id, properties=properties)
    
    def create_relationship(self, source: str, relation: str, target: str, properties: dict = None):
        """
        Create a relationship between two nodes.
        
        Args:
            source: Source node ID
            relation: Relationship type (e.g., FOUNDED, WORKS_AT)
            target: Target node ID
            properties: Additional properties for the relationship
        """
        if properties is None:
            properties = {}
        
        # Sanitize relationship name (Neo4j requires valid identifiers)
        relation = relation.upper().replace(" ", "_").replace("-", "_")
        
        query = f"""
        MATCH (a {{id: $source}})
        MATCH (b {{id: $target}})
        MERGE (a)-[r:{relation}]->(b)
        SET r += $properties
        RETURN r
        """
        
        with self.driver.session() as session:
            session.run(query, source=source, target=target, properties=properties)
    
    def add_extraction_result(self, extraction: dict):
        """
        Add extracted nodes and edges to the graph.
        
        Args:
            extraction: Dictionary with 'nodes' and 'edges' from the extractor
        """
        # Create nodes
        for node in extraction.get("nodes", []):
            node_id = node.get("id", "")
            node_type = node.get("type", "Entity")
            properties = {k: v for k, v in node.items() if k not in ["id", "type"]}
            self.create_node(node_id, node_type, properties)
        
        # Create relationships
        for edge in extraction.get("edges", []):
            source = edge.get("source", "")
            relation = edge.get("relation", "RELATED_TO")
            target = edge.get("target", "")
            properties = edge.get("properties", {})
            
            if source and target:
                self.create_relationship(source, relation, target, properties)
    
    def find_path(self, start_node: str, end_node: str, max_depth: int = 5):
        """
        Find the shortest path between two nodes.
        This is where Graph RAG shines - multi-hop reasoning!
        
        Args:
            start_node: Starting node ID
            end_node: Target node ID
            max_depth: Maximum path length to search
        
        Returns:
            List of paths found
        """
        query = """
        MATCH path = shortestPath(
            (start {id: $start_node})-[*..%d]-(end {id: $end_node})
        )
        RETURN path
        LIMIT 5
        """ % max_depth
        
        with self.driver.session() as session:
            result = session.run(query, start_node=start_node, end_node=end_node)
            paths = []
            for record in result:
                path = record["path"]
                paths.append(path)
            return paths
    
    def query_neighborhood(self, node_id: str, depth: int = 2):
        """
        Get all connected nodes within N hops of a given node.
        
        Args:
            node_id: The central node to query around
            depth: How many hops to traverse
            
        Returns:
            List of connected nodes and relationships
        """
        query = f"""
        MATCH path = (center {{id: $node_id}})-[*1..{depth}]-(connected)
        RETURN DISTINCT connected, relationships(path) as rels
        LIMIT 50
        """
        
        with self.driver.session() as session:
            result = session.run(query, node_id=node_id)
            neighbors = []
            for record in result:
                neighbors.append({
                    "node": dict(record["connected"]),
                    "relationships": [dict(rel) for rel in record["rels"]]
                })
            return neighbors
    
    def semantic_search(self, entity_name: str):
        """
        Simple text-based search for entities.
        
        Args:
            entity_name: Partial or full entity name to search
            
        Returns:
            List of matching nodes
        """
        query = """
        MATCH (n)
        WHERE n.id CONTAINS $entity_name
        RETURN n
        LIMIT 10
        """
        
        with self.driver.session() as session:
            result = session.run(query, entity_name=entity_name)
            return [dict(record["n"]) for record in result]
    
    def get_statistics(self):
        """Get basic graph statistics"""
        with self.driver.session() as session:
            node_count = session.run("MATCH (n) RETURN count(n) as count").single()["count"]
            rel_count = session.run("MATCH ()-[r]->() RETURN count(r) as count").single()["count"]
            
            return {
                "nodes": node_count,
                "relationships": rel_count
            }


# Example usage
if __name__ == "__main__":
    graph = GraphStore()
    
    if graph.connect():
        # Test: Create some sample nodes and relationships
        graph.create_node("Elon Musk", "PERSON")
        graph.create_node("SpaceX", "ORGANIZATION")
        graph.create_node("Tesla", "ORGANIZATION")
        
        graph.create_relationship("Elon Musk", "FOUNDED", "SpaceX", {"year": "2002"})
        graph.create_relationship("Elon Musk", "CEO_OF", "Tesla")
        
        # Get statistics
        stats = graph.get_statistics()
        print(f"Graph Stats: {stats}")
        
        graph.close()
