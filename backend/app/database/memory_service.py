from app.database.database import SessionLocal
from app.database.models import PromptMemory


def save_memory(data):

    db = SessionLocal()

    try:
        memory = PromptMemory(

            original_prompt=data["original_prompt"],

            optimized_prompt=data["optimized_prompt"],

            category=data["category"],

            model_used=data["model_used"],

            response=data["response"],

            provider=data.get("provider"),

            tokens_before=data["tokens_before"],

            tokens_after=data["tokens_after"],

            quality_score=data["quality_score"],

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


def get_memory():

    db = SessionLocal()

    try:
        memories = db.query(
            PromptMemory
        ).all()

        return memories

    finally:
        db.close()