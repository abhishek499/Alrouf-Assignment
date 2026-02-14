import os
import chromadb
from chromadb.utils import embedding_functions
from .llm_client import get_llm_client

# Configuration
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "..", "chroma_db")
COLLECTION_NAME = "rag_collection"

class RAGEngine:
    def __init__(self):
        self.chroma_client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
        
        self.emb_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="paraphrase-multilingual-MiniLM-L12-v2"
        )
        
        self.collection = self.chroma_client.get_collection(
            name=COLLECTION_NAME,
            embedding_function=self.emb_fn
        )
        
        self.llm_client = get_llm_client()

    def query(self, user_query: str, n_results: int = 3) -> str:
        # Retrieve chunks with distances
        results = self.collection.query(
            query_texts=[user_query],
            n_results=n_results
        )
        
        # Extract documents, metadatas, and distances
        retrieved_chunks = results["documents"][0] if results["documents"] else []
        retrieved_metadatas = results["metadatas"][0] if results["metadatas"] else []
        distances = results["distances"][0] if results["distances"] else []

        # Check for empty retrieval
        if not retrieved_chunks:
            return "I cannot answer this based on the provided documents."

        # Check for relevance threshold (out of scope detection)
        # Tuning showed in-scope < 0.3, out-scope (Mars) > 0.6.
        # Threshold: 0.5
        if distances and distances[0] > 0.5:
             return "I cannot answer this based on the provided documents. (Query implies a topic outside of the knowledge base)"

        # Prepare context with citations
        # We pass raw chunks to LLM, but we can also format them with source info for the prompt
        context_for_llm = []
        unique_sources = set()
        
        for i, chunk in enumerate(retrieved_chunks):
            source = retrieved_metadatas[i].get("source", "Unknown")
            unique_sources.add(source)
            context_for_llm.append(f"Content: {chunk}\nSource: {source}")

        # Generate answer
        answer = self.llm_client.generate_answer(user_query, context_for_llm)
        
        # Append naive citations if not already present in the LLM answer
        # The LLM is instructed to cite, but we can force it here for safety or standardized output
        if "Source:" not in answer:
             answer += f"\n\nSources: {', '.join(unique_sources)}"
             
        return answer
