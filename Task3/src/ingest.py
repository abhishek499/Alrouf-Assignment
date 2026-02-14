import os
import glob
from typing import List, Dict
import chromadb
from chromadb.utils import embedding_functions

# Configuration
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "..", "chroma_db")
COLLECTION_NAME = "rag_collection"

def load_documents(data_dir: str) -> List[Dict[str, str]]:
    """Loads all .txt files from the data directory."""
    documents = []
    file_paths = glob.glob(os.path.join(data_dir, "*.txt"))
    
    for file_path in file_paths:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
                if text.strip():
                     documents.append({
                        "id": os.path.basename(file_path),
                        "text": text,
                        "source": os.path.basename(file_path)
                    })
        except Exception as e:
            print(f"Error loading {file_path}: {e}")
            
    print(f"Loaded {len(documents)} documents.")
    return documents

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """Simple chunking with overlap."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

def ingest():
    """Main ingestion function."""
    print("Starting ingestion...")
    
    # Initialize ChromaDB
    chroma_client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    
    # Use sentence-transformers for embeddings
    # Using a multilingual model for better AR/EN support
    emb_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="paraphrase-multilingual-MiniLM-L12-v2"
    )

    # Get or create collection
    collection = chroma_client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=emb_fn
    )

    documents = load_documents(DATA_DIR)
    
    ids = []
    chunk_texts = []
    metadatas = []

    for doc in documents:
        chunks = chunk_text(doc["text"])
        for i, chunk in enumerate(chunks):
            chunk_id = f"{doc['id']}_chunk_{i}"
            ids.append(chunk_id)
            chunk_texts.append(chunk)
            metadatas.append({"source": doc["source"]})

    if not ids:
        print("No documents to ingest.")
        return

    # Add to collection (upsert to handle re-runs)
    collection.upsert(
        ids=ids,
        documents=chunk_texts,
        metadatas=metadatas
    )

    print(f"Ingested {len(ids)} chunks into ChromaDB.")

if __name__ == "__main__":
    ingest()
