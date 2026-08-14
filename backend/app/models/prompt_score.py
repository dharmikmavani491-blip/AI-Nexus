from pydantic import BaseModel
from typing import List


class PromptScore(BaseModel):
    score: int
    strengths: List[str]
    missing: List[str]
    suggestions: List[str]