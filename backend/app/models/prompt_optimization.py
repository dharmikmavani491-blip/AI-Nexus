from pydantic import BaseModel


class PromptOptimization(BaseModel):
    original_prompt: str
    optimized_prompt: str

    original_tokens: int
    optimized_tokens: int

    token_saving_percent: float

    optimization_type: str