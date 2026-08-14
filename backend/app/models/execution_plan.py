from pydantic import BaseModel
from typing import List

from app.models.execution_step import ExecutionStep


class ExecutionPlan(BaseModel):
    steps: List[ExecutionStep]