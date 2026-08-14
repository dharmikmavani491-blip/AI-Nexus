from pydantic import BaseModel
from typing import List


class PromptNode(BaseModel):
    version: int
    parent_version: int | None
    quality_score: float


class PromptLineage(BaseModel):
    nodes: List[PromptNode]