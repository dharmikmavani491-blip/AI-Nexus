from pydantic import BaseModel
from typing import List


class ResponseValidator(BaseModel):
    valid: bool
    score: int
    passed_checks: List[str]
    failed_checks: List[str]
    suggestions: List[str]