from pydantic import BaseModel


class PromptCompare(BaseModel):
    model: str
    prompt: str