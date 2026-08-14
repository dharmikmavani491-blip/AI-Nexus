from fastapi import APIRouter

from app.models.task import TaskRequest
from app.services.analyzer_service import analyze_task

router = APIRouter(
    prefix="/analyzer",
    tags=["Task Analyzer"]
)


@router.post("/")
def analyze(request: TaskRequest):
    return analyze_task(request.task)