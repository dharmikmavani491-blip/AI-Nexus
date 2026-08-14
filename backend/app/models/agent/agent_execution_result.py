from typing import Optional

from pydantic import BaseModel


class AgentExecutionResult(BaseModel):
    """
    Represents the result of executing one Agent step.
    """

    step_number: int

    attempt_number: int = 1

    status: str

    result: Optional[str] = None

    error: Optional[str] = None

    execution_time_ms: Optional[float] = None

    completed_at: Optional[str] = None