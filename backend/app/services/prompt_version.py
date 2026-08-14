from datetime import datetime

from app.models.prompt_version import PromptVersion


def create_prompt_version(
    version: int,
    original_prompt: str,
    optimized_prompt: str,
    quality_score: float,
    model_used: str,
    category: str,
) -> PromptVersion:

    return PromptVersion(
        version=version,
        original_prompt=original_prompt,
        optimized_prompt=optimized_prompt,
        quality_score=quality_score,
        created_at=datetime.utcnow(),
        model_used=model_used,
        category=category,
    )