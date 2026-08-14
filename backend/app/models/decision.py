from pydantic import BaseModel

class Decision(BaseModel):
    recommended_model: str
    confidence: int
    reason: str
    estimated_cost: str
    estimated_speed: str