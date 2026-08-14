
from datetime import datetime

from app.database.database import SessionLocal
from app.database.models import PromptMemory
from app.core.ranking_config import (
    SIMILARITY_WEIGHT,
    USAGE_WEIGHT,
    RATING_WEIGHT,
    SUCCESS_WEIGHT,
)


def save_memory(data):
    db = SessionLocal()

    try:
        memory = PromptMemory(
            original_prompt=data["original_prompt"],
            optimized_prompt=data["optimized_prompt"],
            category=data["category"],
            model_used=data["model_used"],
            response=data.get("response"),

            tokens_before=data["tokens_before"],
            tokens_after=data["tokens_after"],

            quality_score=data["quality_score"],

            provider=data.get("provider"),
            input_tokens=data.get("input_tokens"),
            output_tokens=data.get("output_tokens"),
            total_tokens=data.get("total_tokens"),

            execution_status=data.get("execution_status"),
            execution_cost=data.get("execution_cost"),
            execution_time_ms=data.get("execution_time_ms"),
        )

        db.add(memory)
        db.commit()
        db.refresh(memory)

        return memory

    finally:
        db.close()





def get_memory(memory_id: int | None = None):
    db = SessionLocal()

    try:
        if memory_id is None:
            return db.query(PromptMemory).all()

        return (
            db.query(PromptMemory)
            .filter(PromptMemory.id == memory_id)
            .first()
        )

    finally:
        db.close()
        
def get_all_memory():
    db = SessionLocal()

    try:
        return db.query(PromptMemory).all()

    finally:
        db.close()


def delete_memory(memory_id: int):
    """
    Delete a single memory by ID.
    Used by DELETE /memory/{memory_id}
    """
    db = SessionLocal()

    try:
        memory = (
            db.query(PromptMemory)
            .filter(PromptMemory.id == memory_id)
            .first()
        )

        if memory is None:
            return None

        db.delete(memory)
        db.commit()

        return memory

    finally:
        db.close()


def update_memory_usage(
    memory_id: int,
    user_rating: float | None = None,
    success_score: float | None = None,
):
    db = SessionLocal()

    try:
        memory = (
            db.query(PromptMemory)
            .filter(PromptMemory.id == memory_id)
            .first()
        )

        if memory is None:
            return None

        memory.usage_count = (memory.usage_count or 0) + 1
        memory.last_used = datetime.now()

        if user_rating is not None:
            memory.user_rating = user_rating

        if success_score is not None:
            memory.success_score = success_score

        db.commit()
        db.refresh(memory)

        return memory

    finally:
        db.close()


def calculate_memory_ranking_score(
    memory,
    similarity: float = 0.0,
):
    """
    Calculate the unified memory retrieval ranking score.

    Ranking signals:
    - Semantic similarity: 70%
    - Usage: 10%
    - User rating: 10%
    - Success score: 10%
    """

    usage_score = min(
        (memory.usage_count or 0) / 100,
        1.0,
    )

    rating_score = (
        (memory.user_rating or 0.0) / 5.0
    )

    success_score = (
        (memory.success_score or 0.0) / 100.0
    )

    ranking_score = (
        similarity * SIMILARITY_WEIGHT
        + usage_score * USAGE_WEIGHT
        + rating_score * RATING_WEIGHT
        + success_score * SUCCESS_WEIGHT
    )

    return float(ranking_score)


def rank_memories():
    db = SessionLocal()

    try:
        memories = db.query(PromptMemory).all()

        return sorted(
            memories,
            key=lambda memory: (
                calculate_memory_ranking_score(memory),
                memory.id or 0,
            ),
            reverse=True,
        )

    finally:
        db.close()

