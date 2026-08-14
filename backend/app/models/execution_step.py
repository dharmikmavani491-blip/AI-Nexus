from pydantic import BaseModel


class ExecutionStep(BaseModel):
    step: int
    title: str
    description: str