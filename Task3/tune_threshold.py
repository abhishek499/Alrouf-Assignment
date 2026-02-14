import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.rag import RAGEngine

def check_distances():
    engine = RAGEngine()
    
    queries = [
        ("In Scope (EN)", "When was AI founded?"),
        ("In Scope (AR)", "ما هي مصادر الطاقة المتجددة؟"),
        ("Out of Scope", "What is the capital of Mars?"),
        ("Out of Scope", "How do I bake a cake?"),
        ("Out of Scope", "Who won the 2022 World Cup?")
    ]
    
    print(f"{'Type':<15} | {'Distance':<10} | {'Query'}")
    print("-" * 60)
    
    for q_type, q_text in queries:
        # We need to access the collection directly to get metadata/distances debugging
        results = engine.collection.query(
            query_texts=[q_text],
            n_results=1
        )
        distance = results['distances'][0][0]
        print(f"{q_type:<15} | {distance:.4f}     | {q_text}")

if __name__ == "__main__":
    check_distances()
