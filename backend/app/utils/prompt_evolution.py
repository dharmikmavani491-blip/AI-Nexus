from app.models.prompt_evolution import PromptEvolution
from app.utils.token_counter import count_tokens


def evolve_prompt(
    original_prompt: str,
    optimized_prompt: str,
    quality_before: int,
    quality_after: int,
    version: int = 1,
):
    # Count tokens using the same tokenizer
    # used by the rest of the analyzer.
    original_tokens = count_tokens(original_prompt)
    optimized_tokens = count_tokens(optimized_prompt)

    # Calculate tokens saved
    token_saved = max(
        0,
        original_tokens - optimized_tokens
    )

    # Calculate token saving percentage
    if original_tokens > 0:
        token_saving_percent = (
            token_saved / original_tokens
        ) * 100
    else:
        token_saving_percent = 0.0

    # Calculate quality improvement percentage
    if quality_before > 0:
        quality_improvement_percent = (
            (quality_after - quality_before)
            / quality_before
        ) * 100
    else:
        quality_improvement_percent = 0.0

    return PromptEvolution(
        original_prompt=original_prompt,
        optimized_prompt=optimized_prompt,

        original_tokens=original_tokens,
        optimized_tokens=optimized_tokens,

        token_saved=token_saved,
        token_saving_percent=round(
            token_saving_percent,
            2
        ),

        quality_before=quality_before,
        quality_after=quality_after,

        quality_improvement_percent=round(
            quality_improvement_percent,
            2
        ),

        version=version
    )