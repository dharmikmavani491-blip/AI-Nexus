from pydantic import BaseModel


class PromptRollback(BaseModel):
    rollback_to_version: int
    restored_prompt: str
    quality_score: float
    success: bool