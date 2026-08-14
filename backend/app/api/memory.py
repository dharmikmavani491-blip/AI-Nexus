from fastapi import APIRouter

from app.memory.memory_search import search_memory
from app.memory.memory_service import (
    get_all_memory,
    get_memory,
    delete_memory,
)
from app.memory.memory_learning import (
    rate_memory,
    update_success,
)

router = APIRouter(
    prefix="/memory",
    tags=["Memory"]
)


@router.get("/")
def read_all_memory():
    return get_all_memory()


@router.get("/search")
def search(query: str, top_k: int = 5):
    return search_memory(query, top_k)


@router.get("/{memory_id}")
def read_memory(memory_id: int):
    return get_memory(memory_id)


@router.delete("/{memory_id}")
def remove_memory(memory_id: int):
    return delete_memory(memory_id)

@router.put("/{memory_id}/rating")
def update_rating(memory_id: int, rating: float):
    return rate_memory(memory_id, rating)

@router.put("/{memory_id}/success")
def update_memory_success(memory_id: int, success: float):
    return update_success(memory_id, success)