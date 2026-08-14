from pydantic import BaseModel
from typing import Optional


class AgentState(BaseModel):
    task: str

    agent_state_id: Optional[int] = None

    status: str = "initialized"

    category: Optional[str] = None
    domain: Optional[str] = None
    difficulty: Optional[str] = None

    current_step: int = 0
    total_steps: int = 0

    previous_action: Optional[str] = None
    next_action: Optional[str] = None
    step_result: Optional[str] = None

    # Agent decision information
    recommended_model: Optional[str] = None
    decision_confidence: Optional[int] = None
    decision_reason: Optional[str] = None
    estimated_cost: Optional[str] = None
    estimated_speed: Optional[str] = None