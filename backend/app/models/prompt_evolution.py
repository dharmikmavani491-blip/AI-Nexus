from pydantic import BaseModel


class PromptEvolution(BaseModel):
    original_prompt: str
    optimized_prompt: str

    original_tokens: int
    optimized_tokens: int

    token_saved: int
    token_saving_percent: float

    quality_before: int
    quality_after: int

    quality_improvement_percent: float

    version: int