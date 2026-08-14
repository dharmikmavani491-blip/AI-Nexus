from sklearn.metrics.pairwise import cosine_similarity

from app.database.database import SessionLocal
from app.database.models import PromptMemory
from app.embeddings.embedding_service import create_embedding
from app.memory.memory_learning import increase_usage
from app.memory.memory_service import calculate_memory_ranking_score


def search_memory(query: str, top_k: int = 5):
    # Invalid retrieval request
    if not query or not query.strip():
        return []

    if top_k <= 0:
        return []

    db = SessionLocal()

    try:
        memories = db.query(PromptMemory).all()

        # No memories available
        if not memories:
            return []

        # Create embedding for search query
        query_embedding = create_embedding(query)

        results = []

        for memory in memories:

            # Skip records without embeddings
            if memory.embedding is None:
                continue

            similarity = cosine_similarity(
                [query_embedding],
                [memory.embedding],
            )[0][0]

            # Calculate unified memory ranking score
            ranking_score = calculate_memory_ranking_score(
                memory,
                similarity=float(similarity),
            )

            # Normalized ranking signals
            usage_score = min(
                (memory.usage_count or 0) / 100,
                1.0,
            )

            rating_score = (
                (memory.user_rating or 0.0) / 5.0
            )

            results.append(
    {
        "id": memory.id,

        "original_prompt": memory.original_prompt,
        "optimized_prompt": memory.optimized_prompt,

        "category": memory.category,
        "model_used": memory.model_used,
        "response": memory.response,

        "tokens_before": memory.tokens_before,
        "tokens_after": memory.tokens_after,

        "quality_score": memory.quality_score,

        # AI execution metrics
        "provider": memory.provider,
        "input_tokens": memory.input_tokens,
        "output_tokens": memory.output_tokens,
        "total_tokens": memory.total_tokens,

        "execution_status": memory.execution_status,
        "execution_cost": memory.execution_cost,
        "execution_time_ms": memory.execution_time_ms,

        "improvement_percent": (
            (
                (memory.tokens_before - memory.tokens_after)
                / memory.tokens_before
            ) * 100
            if memory.tokens_before
            else 0.0
        ),

        # Memory intelligence metrics
        "usage_count": memory.usage_count,
        "last_used": memory.last_used,
        "user_rating": memory.user_rating,
        "success_score": memory.success_score,

        # Retrieval intelligence
        "similarity": float(similarity),
        "usage_score": float(usage_score),
        "rating_score": float(rating_score),
        "ranking_score": float(ranking_score),
    }
)

        # No usable memories
        if not results:
            return []

        # Highest ranked memories first
        results.sort(
            key=lambda item: (
                item["ranking_score"],
                item["id"],
            ),
            reverse=True,
        )

        top_results = results[:top_k]

        # Retrieval itself counts as memory usage
        for result in top_results:
            increase_usage(result["id"])

        return top_results

    finally:
        db.close()