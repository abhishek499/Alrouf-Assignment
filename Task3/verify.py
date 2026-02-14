import sys
import os

# Add current directory to path so we can import src
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.rag import RAGEngine

def test():
    print("Initializing RAG Engine for verification...")
    try:
        engine = RAGEngine()
    except Exception as e:
        print(f"Failed to initialize engine: {e}")
        return

    queries = [
        "When was AI founded?",
        "ما هي مصادر الطاقة المتجددة؟",
        "Who was the first human in space?",
        "What is the capital of Mars? (Out of scope test)"
    ]
    
    for q in queries:
        print(f"\nQuery: {q}")
        try:
            ans = engine.query(q)
            print(f"Answer: {ans}")
        except Exception as e:
            print(f"Error querying: {e}")
        print("-" * 30)

if __name__ == "__main__":
    test()
