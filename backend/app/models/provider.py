from pydantic import BaseModel


class Provider(BaseModel):
    provider: str
    model: str
    reason: str
    context_window: int
    speed: str
    cost: str