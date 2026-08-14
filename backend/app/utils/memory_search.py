from difflib import SequenceMatcher

from app.memory.memory_service import get_all_memory


def search_similar_memory(prompt: str):

    memories = get_all_memory()

    best_memory = None
    best_score = 0

    for memory in memories:

        score = SequenceMatcher(
            None,
            prompt.lower(),
            memory.original_prompt.lower()
        ).ratio()

        if score > best_score:
            best_score = score
            best_memory = memory

    return {
        "memory": best_memory,
        "similarity": round(best_score * 100, 2)
    }