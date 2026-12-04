
import requests


class LLMService:

    def __init__(self):
        self.ollama_url = "http://host.docker.internal:11434/api/generate"
        self.model = "llama3.2:3b"

    def generate_answer(self, question: str, context: str):

        prompt = f"""
You are an AI assistant for Anvaya Agentic AI Platform.

Answer the user's question using only the context provided below.
If the answer is not available in the context, say so clearly.

Context:
{context}

Question:
{question}

Answer:
"""

        try:
            response = requests.post(
                self.ollama_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=120
            )

            response.raise_for_status()

            result = response.json()

            return result.get("response", "").strip()

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                f"Ollama connection failed: {error}"
            )


llm_service = LLMService()
