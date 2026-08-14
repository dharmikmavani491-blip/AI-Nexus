from pydantic import BaseModel

from app.models.agent.agent_state import AgentState
from app.models.task import TaskResponse


class AgentResponse(BaseModel):
    state: AgentState
    analysis: TaskResponse