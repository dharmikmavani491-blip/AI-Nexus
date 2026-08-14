
from app.services.providers.base import AIProviderAdapter


class AnthropicAdapter(AIProviderAdapter):

    def execute(self, prompt: str, model: str) -> str:
        return f"Anthropic execution placeholder for {model}"
