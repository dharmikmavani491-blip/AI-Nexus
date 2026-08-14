from pydantic import BaseModel
from typing import List


class AICapability(BaseModel):
    model: str
    coding: int
    reasoning: int
    mathematics: int
    writing: int
    research: int
    vision: int
    tool_use: int
    speed: int
    context_window: str
    strengths: List[str]
    weaknesses: List[str]