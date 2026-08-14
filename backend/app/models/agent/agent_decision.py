from pydantic import BaseModel
from typing import Optional


class AgentDecision(BaseModel):
    """
    Represents the Agent's decision for its next action.
    """

    agent_state_id: Optional[int] = None

    next_action: Optional[str] = None

    recommended_model: Optional[str] = None

    confidence: Optional[int] = None

    reason: Optional[str] = None

    estimated_cost: Optional[str] = None

    estimated_speed: Optional[str] = None

    should_retry: bool = False

    should_escalate: bool = False