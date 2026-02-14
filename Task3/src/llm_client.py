import os
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from openai import OpenAI

class LLMClient(ABC):
    @abstractmethod
    def generate_answer(self, query: str, context_chunks: List[str]) -> str:
        pass

class MockLLMClient(LLMClient):
    def generate_answer(self, query: str, context_chunks: List[str]) -> str:
        # Simple heuristic to simulate an answer based on context
        if not context_chunks:
            return "I cannot answer this based on the provided documents. (Mock Response)"
        
        # Determine language (rough heuristic)
        is_arabic = any("\u0600" <= c <= "\u06FF" for c in query)
        
        # In Mock mode, we just return the most relevant chunk directly
        # so the user can see the answer exists in the data.
        top_context = context_chunks[0]
        
        if is_arabic:
            return f"**نموذج تجريبي (بدون مفتاح API)**: إليك المعلومات المسترجعة:\n\n\"{top_context}\"\n"
        else:
            return f"**Mock Mode (No API Key)**: Here is the relevant information found in the documents:\n\n\"{top_context}\"\n"

class OpenAILLMClient(LLMClient):
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)

    def generate_answer(self, query: str, context_chunks: List[str]) -> str:
        if not context_chunks:
            return "I cannot answer this based on the provided documents."

        system_prompt = """You are a helpful Q&A assistant. 
Answer the user's question STRICTLY based on the provided context chunks. 
If the answer is not in the context, say "I cannot answer this based on the provided documents."
Cite the sources by referring to the context if possible, but the main goal is accuracy.
Support both Arabic and English. Answer in the same language as the user's question.
"""
        
        context_text = "\n\n---\n\n".join(context_chunks)
        user_prompt = f"Context:\n{context_text}\n\nQuestion: {query}"

        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.0
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating answer: {str(e)}"

def get_llm_client() -> LLMClient:
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        print("[INFO] Using OpenAI LLM Client")
        return OpenAILLMClient(api_key)
    else:
        print("[INFO] OPENAI_API_KEY not found. Using Mock LLM Client.")
        return MockLLMClient()
