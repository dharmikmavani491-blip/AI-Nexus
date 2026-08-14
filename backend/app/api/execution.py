from fastapi import APIRouter
from pydantic import BaseModel

from app.models.ai_execution import AIExecutionResult
from app.services.ai_execution_service import execute_ai


router = APIRouter(
    prefix="/execution",
    tags=["AI Execution"],
)


class AIExecutionRequest(BaseModel):
    provider: str
    model: str
    prompt: str


@router.post("/", response_model=AIExecutionResult)
def execute(request: AIExecutionRequest):
    return execute_ai(
        provider=request.provider,
        model=request.model,
        prompt=request.prompt,
    )