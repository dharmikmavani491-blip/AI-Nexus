from pydantic import BaseModel
from typing import Optional


class AIExecutionResult(BaseModel):
    provider: str
    model: str

    status: str

    response: str

    # --------------------------------------------------------
    # Structured failure information
    # --------------------------------------------------------

    error_type: Optional[str] = None
    error_category: Optional[str] = None
    error_message: Optional[str] = None
    user_message: Optional[str] = None

    # --------------------------------------------------------
    # Execution metrics
    # --------------------------------------------------------

    input_tokens: int
    output_tokens: int
    total_tokens: int

    estimated_cost: float
    execution_time_ms: float