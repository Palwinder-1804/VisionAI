import ollama

from app.core.config import settings


class OllamaService:

    def __init__(self):

        self._client = ollama.Client(
            host=settings.OLLAMA_BASE_URL
        )

    def analyze_scene(self, prompt):

        response = self._client.chat(
            model=settings.OLLAMA_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
        )

        return response["message"]["content"]