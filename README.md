# Ollama RAG System

A Retrieval-Augmented Generation (RAG) system built with Ollama, LangChain, and Chroma that enables intelligent document querying and interaction through multiple interfaces.

## Features

- **PDF Processing**: Ingest and process PDF documents with text extraction and chunking
- **Vector Storage**: Efficiently store and retrieve document embeddings using Chroma
- **Multiple Interfaces**:
  - REST API for programmatic access
  - Streamlit web application for interactive querying
  - Voice interface for hands-free interaction
- **Local LLM Integration**: Powered by Ollama with customizable models
- **Semantic Search**: Find relevant documents based on meaning, not just keywords
- **Document Categorization**: Organize and classify documents efficiently

## Tech Stack

- **Ollama**: Local LLM inference engine
- **LangChain**: Framework for building RAG pipelines
- **Chroma**: Vector database for embeddings
- **Streamlit**: Web UI for interactive queries
- **FastEmbed**: Fast embedding generation
- **Unstructured**: Document parsing and processing

## Installation

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Ollama**: Download from [ollama.ai](https://ollama.ai)

3. **Pull required models**:
   ```bash
   ollama pull llama3.2
   ollama pull nomic-embed-text
   ```

## Usage

### Basic RAG Pipeline
```bash
python pdf_rag.py
```
Processes a PDF file and stores embeddings in the vector database.

### Streamlit Web Interface
```bash
streamlit run pdf_rag_streamlit.py
```
Launch an interactive web interface for querying documents.

### REST API
```bash
python rag_api.py
```
Start the API server for programmatic access.

### Voice Interface
```bash
python rag_voice.py
```
Enable voice-based document querying.

## Project Structure

- `pdf_rag.py` - Core RAG implementation
- `pdf_rag_streamlit.py` - Streamlit web UI
- `rag_api.py` - REST API server
- `rag_voice.py` - Voice interface
- `categorazer.py` - Document categorization utility
- `Modelfile` - Custom Ollama model configuration
- `chroma_db/` - Vector database storage
- `data/` - Input documents directory

## Configuration

Edit `Modelfile` to customize the Ollama model behavior:
- Adjust `temperature` parameter for creativity vs. consistency
- Modify system prompt for different assistant personalities

## Requirements

- Ollama (running locally)
- Python 3.8+
- 2GB+ RAM (minimum)
- Storage space for vector embeddings

## License

MIT
