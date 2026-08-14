from typing import Optional

from pydantic import BaseModel


class AgentHistoryContext(BaseModel):
    """
    Represents execution-history context available
    to the AI Nexus Agent intelligence layer.
    """

    agent_state_id: int

    total_results: int = 0

    completed_steps: int = 0

    failed_steps: int = 0

    last_step_number: Optional[int] = None

    last_status: Optional[str] = None

    last_result: Optional[str] = None

    # -------------------------------------------------
    # Previous execution result awareness
    # -------------------------------------------------

    previous_step_number: Optional[int] = None

    previous_status: Optional[str] = None

    previous_result: Optional[str] = None

    previous_error: Optional[str] = None

    previous_execution_time_ms: Optional[float] = None

    previous_completed_at: Optional[str] = None

    failure_count: int = 0
    consecutive_failures: int = 0
    has_failure_pattern: bool = False