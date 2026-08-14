from app.models.prompt_optimization import PromptOptimization
from app.utils.token_counter import count_tokens


def build_prompt_optimization(
    original_prompt: str,
    optimized_prompt: str,
    category: str,
) -> PromptOptimization:

    # Count both prompts using the same tokenizer
    original_tokens = count_tokens(original_prompt)
    optimized_tokens = count_tokens(optimized_prompt)

    # Calculate token saving percentage
    if original_tokens == 0:
        token_saving_percent = 0.0
    else:
        token_saving_percent = round(
            ((original_tokens - optimized_tokens) / original_tokens) * 100,
            2
        )

    return PromptOptimization(
        original_prompt=original_prompt,
        optimized_prompt=optimized_prompt,
        original_tokens=original_tokens,
        optimized_tokens=optimized_tokens,
        token_saving_percent=token_saving_percent,
        optimization_type=f"{category} Template",
    )