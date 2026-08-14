from typing import Optional

from pydantic import BaseModel


class AgentHistoricalIntelligence(BaseModel):
    """
    Represents intelligence derived from the Agent's
    historical execution outcomes.
    """

    agent_state_id: int

    total_results: int = 0

    successful_results: int = 0

    failed_results: int = 0

    success_rate: float = 0.0

    historical_reliability: str = "unknown"

    recommendation: Optional[str] = None