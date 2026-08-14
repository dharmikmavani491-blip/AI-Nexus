from pydantic import BaseModel


class PromptTemplate(BaseModel):
    title: str
    description: str
    prompt: str