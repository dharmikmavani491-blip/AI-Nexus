from pydantic import BaseModel
from typing import List

from app.models.prompt_version import PromptVersion


class PromptHistory(BaseModel):
    total_versions: int
    current_version: int
    versions: List[PromptVersion]