from pydantic import BaseModel
from datetime import datetime


class MemoryResponse(BaseModel):
    id: int | None = None

    original_prompt: str
    optimized_prompt: str

    category: str
    model_used: str
    response: str

    tokens_before: int
    tokens_after: int

    quality_score: int

    # AI execution metrics
    provider: str
    input_tokens: int
    output_tokens: int
    total_tokens: int

    execution_status: str
    execution_cost: float
    execution_time_ms: float

    improvement_percent: float

    created_at: datetime