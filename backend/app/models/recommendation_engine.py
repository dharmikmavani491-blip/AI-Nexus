from pydantic import BaseModel


class RecommendationEngine(BaseModel):
    best_model: str
    confidence: int
    reason: str