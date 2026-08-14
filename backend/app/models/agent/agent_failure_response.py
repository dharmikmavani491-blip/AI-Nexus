from typing import Optional

from pydantic import BaseModel


class AgentFailureResponse(BaseModel):
    """Represents the Agent response to a detected failure pattern."""

    agent_state_id: int

    failure_count: int = 0
    consecutive_failures: int = 0

    should_retry: bool = False
    should_escalate: bool = False

    reason: Optional[str] = None