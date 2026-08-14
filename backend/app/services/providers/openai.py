import os

from dotenv import load_dotenv
from openai import OpenAI

from app.services.providers.base import AIProviderAdapter

load_dotenv()


class OpenAIAdapter(AIProviderAdapter):

    def execute(self, prompt: str, model: str) -> str:

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is not configured."
            )

        # AI Nexus internal model name -> OpenAI API model ID
        model_mapping = {
            "GPT-5.5": "gpt-5.5",
            "GPT-5.4": "gpt-5.4",
            "GPT-5.2": "gpt-5.2",
            "GPT-5.1": "gpt-5.1",
            "GPT-5": "gpt-5",
            "GPT-4.1": "gpt-4.1",
            "GPT-4o": "gpt-4o",
            "GPT-4o-mini": "gpt-4o-mini",
        }

        api_model = model_mapping.get(model, model)

        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model=api_model,
            input=prompt,
        )

        return response.output_text