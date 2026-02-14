# Simple RAG Q&A System

A lightweight Retrieval-Augmented Generation (RAG) system supporting Arabic and English, built with Python, ChromaDB, and SentenceTransformers.

## Features
- **Multilingual Support**: Handles English and Arabic documents and queries.
- **Local Embeddings**: Uses `sentence-transformers` (Paraphrase Multilingual MiniLM) locally.
- **Vector Store**: Uses ChromaDB for efficient storage and retrieval.
- **Pluggable LLM**: 
  - **Mock (Default)**: Runs completely offline without API keys. Returns the exact retrieved text as the answer.
  - **OpenAI**: Optional. Uses GPT-3.5 if `OPENAI_API_KEY` is set.
- **Citations**: Provides source file names for answers.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Configuration**:
   The system runs out-of-the-box in Mock Mode.
   To enable OpenAI, copy the example file and add your key:
   ```bash
   cp .env.example .env
   # Edit .env to add OPENAI_API_KEY
   ```

## Quick Start

### Option 1: One-Click (Windows)
Double-click `run.bat` to set up and run the system automatically.

### Option 2: Docker
1. **Build the image**:
   ```bash
   docker build -t rag-qa .
   ```
2. **Run the container**:
   ```bash
   docker run -it rag-qa
   ```

### Option 3: Manual Setup
1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Ingest Documents**:
   ```bash
   python src/ingest.py
   ```
3. **Run Q&A CLI**:
   ```bash
   python src/cli.py
   ```

## Project Structure
- `data/`: Document source files.
- `src/ingest.py`: Document processing and indexing.
- `src/rag.py`: Core retrieval and generation logic.
- `src/llm_client.py`: LLM abstraction.
- `src/cli.py`: Command-line interface.
