from datetime import datetime

from app.database.database import SessionLocal
from app.database.models import PromptMemory


def update_memory_usage(memory_id: int):
    db = SessionLocal()

    memory = (
        db.query(PromptMemory)
        .filter(PromptMemory.id == memory_id)
        .first()
    )

    if memory:

        memory.usage_count += 1
        memory.last_used = datetime.utcnow()

        db.commit()
        db.refresh(memory)

    db.close()


def rate_memory(memory_id: int, rating: float):
    db = SessionLocal()

    memory = (
        db.query(PromptMemory)
        .filter(PromptMemory.id == memory_id)
        .first()
    )

    if memory:

        memory.user_rating = rating

        db.commit()
        db.refresh(memory)

    db.close()


def update_success(memory_id: int, success: float):
    db = SessionLocal()

    memory = (
        db.query(PromptMemory)
        .filter(PromptMemory.id == memory_id)
        .first()
    )

    if memory:

        memory.success_score = success

        db.commit()
        db.refresh(memory)

    db.close()