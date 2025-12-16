import ollama
from typing import Dict, Any
from app.core.config import LLM_MODEL, SYSTEM_PROMPT

class ChatService:
    @staticmethod
    def build_prompt(query: str, relevant_chunks: list[str]) -> Dict[str, Any]:
        context = "\n\n".join(relevant_chunks)
        return {
            "model": LLM_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": f"Contexte :\n{context}\n\nQuestion : {query}"
                }
            ]
        }

    @staticmethod
    async def get_response(query: str, relevant_chunks: list[str]) -> str:
        try:
            prompt = ChatService.build_prompt(query, relevant_chunks)
            response = ollama.chat(**prompt)
            return response["message"]["content"]
        except Exception as e:
            raise Exception(f"Erreur lors de la génération de la réponse: {str(e)}") 