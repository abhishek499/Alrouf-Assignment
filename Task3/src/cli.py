import sys
import os

# Ensure src is in python path if running directly
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from src.rag import RAGEngine

def main():
    print("Initializing RAG System... (this might take a moment to load models)")
    
    try:
        rag_engine = RAGEngine()
    except Exception as e:
        print(f"Error initializing RAG Engine: {e}")
        print("Tip: Did you run ingestion first? (python src/ingest.py)")
        return

    print("\n" + "="*50)
    print("Welcome to the Simple RAG Q&A System!")
    print("Type 'exit' or 'quit' to end the session.")
    print("Supports Arabic and English.")
    print("="*50 + "\n")

    while True:
        try:
            user_query = input("Ask a question: ").strip()
            if not user_query:
                continue
                
            if user_query.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
            
            print("\nThinking...\n")
            response = rag_engine.query(user_query)
            
            print("-" * 20 + " Answer " + "-" * 20)
            print(response)
            print("-" * 50 + "\n")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
