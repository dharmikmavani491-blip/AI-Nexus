from pydantic import BaseModel
from typing import List


class QualityEstimator(BaseModel):
    quality_score: int
    confidence: str
    factors: List[str]
    improvements: List[str]