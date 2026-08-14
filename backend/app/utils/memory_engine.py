from app.models.memory import MemoryResponse
from datetime import datetime


def create_memory(
    original_prompt,
    optimized_prompt,
    category,
    model_used,
    response,
    tokens_before,
    tokens_after,
    quality_score,
    provider,
    input_tokens,
    output_tokens,
    total_tokens,
    execution_status,
    execution_cost,
    execution_time_ms,
):
    return MemoryResponse(
        id=0,

        original_prompt=original_prompt,
        optimized_prompt=optimized_prompt,

        category=category,
        model_used=model_used,
        response=response,

        tokens_before=tokens_before,
        tokens_after=tokens_after,

        quality_score=quality_score,

        # AI execution metrics
        provider=provider,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        total_tokens=total_tokens,

        execution_status=execution_status,
        execution_cost=execution_cost,
        execution_time_ms=execution_time_ms,

        # Token improvement
        improvement_percent=(
            round(
                (
                    (tokens_before - tokens_after)
                    / tokens_before
                ) * 100,
                2,
            )
            if tokens_before > 0
            else 0.0
        ),

        created_at=datetime.now(),
    )