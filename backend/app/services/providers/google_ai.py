
from app.services.providers.base import AIProviderAdapter


class GoogleAIAdapter(AIProviderAdapter):

    def execute(self, prompt: str, model: str) -> str:
        return f"Google AI execution placeholder for {model}"
