import os
import json
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


class EntityExtractor:
    """
    Extracts entities and relationships from text using Groq-powered Llama 3.
    This forms the foundation of our Knowledge Graph construction.
    """
    
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0,
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name="llama3-70b-8192"
        )
    
    def extract_relationships(self, text: str) -> dict:
        """
        Extract structured entities and relationships from unstructured text.
        
        Args:
            text: The input text to analyze
            
        Returns:
            Dictionary with 'nodes' and 'edges' keys
        """
        prompt = f"""
        You are a knowledge graph extraction expert. Extract entities and relationships from the text below.
        
        Rules:
        1. Identify all meaningful entities (people, organizations, concepts, locations, dates, etc.)
        2. Identify relationships between entities (founded, works_at, located_in, etc.)
        3. Use clear, consistent relationship names in UPPERCASE with underscores
        4. Return ONLY valid JSON, no additional text
        
        Format as JSON:
        {{
            "nodes": [
                {{"id": "Entity1", "type": "PERSON"}},
                {{"id": "Entity2", "type": "ORGANIZATION"}}
            ],
            "edges": [
                {{"source": "Entity1", "relation": "FOUNDED", "target": "Entity2", "properties": {{"year": "2002"}}}}
            ]
        }}
        
        Text: {text}
        
        JSON Output:
        """
        
        try:
            response = self.llm.invoke(prompt)
            content = response.content.strip()
            
            # Clean up potential markdown formatting
            if content.startswith("```json"):
                content = content.replace("```json", "").replace("```", "").strip()
            elif content.startswith("```"):
                content = content.replace("```", "").strip()
            
            # Parse JSON
            result = json.loads(content)
            return result
        
        except json.JSONDecodeError as e:
            print(f"JSON parsing error: {e}")
            print(f"Raw response: {content}")
            return {"nodes": [], "edges": []}
        
        except Exception as e:
            print(f"Extraction error: {e}")
            return {"nodes": [], "edges": []}
    
    def batch_extract(self, texts: list) -> list:
        """
        Process multiple text chunks in batch.
        
        Args:
            texts: List of text strings to process
            
        Returns:
            List of extraction results
        """
        results = []
        for i, text in enumerate(texts):
            print(f"Processing chunk {i+1}/{len(texts)}...")
            result = self.extract_relationships(text)
            results.append(result)
        return results


# Example usage and testing
if __name__ == "__main__":
    extractor = EntityExtractor()
    
    # Test with sample text
    sample_text = """
    Elon Musk founded SpaceX in 2002 to revolutionize space travel. 
    He also serves as CEO of Tesla, the electric vehicle manufacturer based in Austin, Texas.
    SpaceX successfully launched the Falcon Heavy rocket in 2018.
    """
    
    result = extractor.extract_relationships(sample_text)
    print(json.dumps(result, indent=2))
