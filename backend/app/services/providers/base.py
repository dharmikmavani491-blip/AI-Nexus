
from abc import ABC, abstractmethod


class AIProviderAdapter(ABC):

    @abstractmethod
    def execute(self, prompt: str, model: str) -> str:
        pass
