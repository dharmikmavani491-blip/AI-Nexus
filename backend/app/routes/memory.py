from fastapi import APIRouter

from app.memory.memory_service import get_memory


router = APIRouter()


@router.get("/memory")
def memory_history():

    return get_memory()