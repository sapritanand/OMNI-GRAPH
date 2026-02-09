"""
Document Processing Utilities
Handles various document formats and text extraction
"""

import os
from pathlib import Path
from typing import List, Dict

# PDF processing
try:
    from pypdf import PdfReader
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("Warning: pypdf not installed. PDF support disabled.")


class DocumentProcessor:
    """
    Utility class for processing various document formats.
    Supports TXT, PDF, and basic text cleaning.
    """
    
    @staticmethod
    def read_text_file(filepath: str) -> str:
        """Read a plain text file"""
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    
    @staticmethod
    def read_pdf_file(filepath: str) -> str:
        """
        Read a PDF file and extract text.
        
        Args:
            filepath: Path to PDF file
            
        Returns:
            Extracted text from all pages
        """
        if not PDF_AVAILABLE:
            raise ImportError("pypdf not installed. Run: pip install pypdf")
        
        text = ""
        reader = PdfReader(filepath)
        
        for page in reader.pages:
            text += page.extract_text() + "\n"
        
        return text
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean and normalize text.
        
        Args:
            text: Raw text to clean
            
        Returns:
            Cleaned text
        """
        # Remove excessive whitespace
        text = ' '.join(text.split())
        
        # Remove common artifacts
        text = text.replace('\x00', '')  # Null bytes
        text = text.replace('\r', '')     # Carriage returns
        
        return text.strip()
    
    @staticmethod
    def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        """
        Split text into overlapping chunks.
        
        Args:
            text: Text to split
            chunk_size: Maximum characters per chunk
            overlap: Number of characters to overlap between chunks
            
        Returns:
            List of text chunks
        """
        if len(text) <= chunk_size:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            
            # Try to break at sentence boundaries
            if end < len(text):
                # Look for period followed by space
                period_idx = text.rfind('. ', start, end)
                if period_idx != -1 and period_idx > start + chunk_size // 2:
                    end = period_idx + 1
            
            chunks.append(text[start:end].strip())
            start = end - overlap
        
        return chunks
    
    @staticmethod
    def chunk_by_sentences(text: str, sentences_per_chunk: int = 5) -> List[str]:
        """
        Split text into chunks based on sentence count.
        
        Args:
            text: Text to split
            sentences_per_chunk: Number of sentences per chunk
            
        Returns:
            List of text chunks
        """
        # Simple sentence splitting (can be improved with NLTK)
        sentences = [s.strip() + '.' for s in text.split('.') if s.strip()]
        
        chunks = []
        for i in range(0, len(sentences), sentences_per_chunk):
            chunk = ' '.join(sentences[i:i + sentences_per_chunk])
            chunks.append(chunk)
        
        return chunks
    
    @staticmethod
    def extract_metadata(filepath: str) -> Dict[str, str]:
        """
        Extract basic metadata from a file.
        
        Args:
            filepath: Path to file
            
        Returns:
            Dictionary of metadata
        """
        path = Path(filepath)
        
        metadata = {
            'filename': path.name,
            'extension': path.suffix,
            'size_bytes': path.stat().st_size,
            'modified': path.stat().st_mtime
        }
        
        return metadata
    
    @classmethod
    def process_file(cls, filepath: str, chunk_size: int = 1000) -> Dict:
        """
        Process a file and return text chunks with metadata.
        
        Args:
            filepath: Path to file
            chunk_size: Size of text chunks
            
        Returns:
            Dictionary with chunks and metadata
        """
        path = Path(filepath)
        extension = path.suffix.lower()
        
        # Extract text based on file type
        if extension == '.txt':
            text = cls.read_text_file(filepath)
        elif extension == '.pdf':
            text = cls.read_pdf_file(filepath)
        else:
            raise ValueError(f"Unsupported file type: {extension}")
        
        # Clean text
        text = cls.clean_text(text)
        
        # Create chunks
        chunks = cls.chunk_text(text, chunk_size=chunk_size)
        
        # Get metadata
        metadata = cls.extract_metadata(filepath)
        
        return {
            'text': text,
            'chunks': chunks,
            'metadata': metadata,
            'chunk_count': len(chunks)
        }
    
    @classmethod
    def process_directory(cls, directory: str, extensions: List[str] = None) -> List[Dict]:
        """
        Process all files in a directory.
        
        Args:
            directory: Path to directory
            extensions: List of file extensions to process (e.g., ['.txt', '.pdf'])
            
        Returns:
            List of processed file results
        """
        if extensions is None:
            extensions = ['.txt', '.pdf']
        
        results = []
        dir_path = Path(directory)
        
        for file_path in dir_path.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in extensions:
                try:
                    result = cls.process_file(str(file_path))
                    results.append(result)
                    print(f"✅ Processed: {file_path.name}")
                except Exception as e:
                    print(f"❌ Error processing {file_path.name}: {e}")
        
        return results


# Example usage
if __name__ == "__main__":
    processor = DocumentProcessor()
    
    # Test with sample data
    sample_file = "../data/sample_data.txt"
    if os.path.exists(sample_file):
        result = processor.process_file(sample_file, chunk_size=500)
        
        print(f"\nFile: {result['metadata']['filename']}")
        print(f"Total characters: {len(result['text'])}")
        print(f"Number of chunks: {result['chunk_count']}")
        print(f"\nFirst chunk preview:")
        print(result['chunks'][0][:200] + "...")
    else:
        print(f"Sample file not found: {sample_file}")
