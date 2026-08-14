from pydantic import BaseModel

class TokenSaving(BaseModel):
    saved_tokens: int
    saving_percent: float