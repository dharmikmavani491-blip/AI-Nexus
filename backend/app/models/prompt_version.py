from pydantic import BaseModel
from datetime import datetime


class PromptVersion(BaseModel):
    version: int

    original_prompt: str
    optimized_prompt: str

    quality_score: float

    created_at: datetime

    model_used: str

    category: str