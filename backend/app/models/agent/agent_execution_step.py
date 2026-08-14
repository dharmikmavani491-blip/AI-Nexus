from pydantic import BaseModel


class AgentExecutionStep(BaseModel):
    """
    Represents one step in the Agent execution plan.
    """

    step_number: int = 0
    title: str
    description: str