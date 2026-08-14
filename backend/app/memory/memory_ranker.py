from app.database.database import SessionLocal
from app.database.models import PromptMemory

from app.utils.memory_ranker import similarity_score


def search_memory(query: str):

    db = SessionLocal()

    memories = db.query(PromptMemory).all()

    db.close()

    ranked = []

    for memory in memories:

        score = similarity_score(
            query,
            memory.original_prompt
        )

        ranked.append(
            {
                "score": round(score, 2),
                "memory": memory
            }
        )

    ranked.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked[:5]