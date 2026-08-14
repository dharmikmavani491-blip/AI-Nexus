from pydantic import BaseModel
from typing import List


class AIModel(BaseModel):
    name: str
    score: int
    strength: str
    estimated_cost: str