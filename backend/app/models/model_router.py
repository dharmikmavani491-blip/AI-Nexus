from pydantic import BaseModel
from typing import List

from app.models.model_info import AIModel


class ModelRouter(BaseModel):
    best_model: AIModel
    ranking: List[AIModel]
    reason: str