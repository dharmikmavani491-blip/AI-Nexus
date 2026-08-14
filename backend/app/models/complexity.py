from pydantic import BaseModel
from typing import List


class Complexity(BaseModel):
    level: str
    score: int
    reasons: List[str]