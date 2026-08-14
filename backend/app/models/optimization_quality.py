
from pydantic import BaseModel
from typing import List


class OptimizationQuality(BaseModel):
    preserved: bool
    score: float
    missing_keywords: List[str]
