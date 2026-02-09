#!/bin/bash

# OmniGraph-RAG Setup Script
# This script helps you set up the OmniGraph-RAG project quickly

echo "🕸️  OmniGraph-RAG Setup Script"
echo "================================"
echo ""

# Check Python version
echo "📋 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ Python version: $python_version"
echo ""

# Create virtual environment
echo "🐍 Creating virtual environment..."
python3 -m venv venv
echo "✅ Virtual environment created"
echo ""

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip
echo "✅ Pip upgraded"
echo ""

# Install requirements
echo "📦 Installing dependencies..."
pip install -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Please edit the .env file with your credentials:"
    echo "   - GROQ_API_KEY (get from https://console.groq.com/)"
    echo "   - NEO4J_PASSWORD (set when creating Neo4j database)"
    echo ""
else
    echo "✅ .env file already exists"
    echo ""
fi

# Create data directory
echo "📁 Creating data directory..."
mkdir -p data
echo "✅ Data directory created"
echo ""

# Create chroma_db directory
echo "📁 Creating ChromaDB directory..."
mkdir -p chroma_db
echo "✅ ChromaDB directory created"
echo ""

# Check if Neo4j is installed
echo "🔍 Checking for Neo4j..."
if command -v neo4j &> /dev/null; then
    echo "✅ Neo4j found"
else
    echo "⚠️  Neo4j not found. Please install Neo4j Desktop:"
    echo "   Download from: https://neo4j.com/download/"
fi
echo ""

# Final instructions
echo "🎉 Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Install Neo4j Desktop from https://neo4j.com/download/"
echo "2. Create a new database in Neo4j Desktop"
echo "3. Edit .env file with your Groq API key and Neo4j credentials"
echo "4. Run the application with: streamlit run src/app.py"
echo ""
echo "📚 For more information, see README.md"
echo ""
echo "🚀 To run the app:"
echo "   source venv/bin/activate  # Activate virtual environment"
echo "   streamlit run src/app.py   # Start the application"
echo ""
