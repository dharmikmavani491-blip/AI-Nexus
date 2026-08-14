def estimate_savings(
    original_tokens: int,
    optimized_tokens: int
):
    """
    Calculate token savings between the original
    and optimized prompt.

    Ensures that:
    - saved_tokens never becomes negative
    - saving_percent stays between 0 and 100
    """

    # Safety validation
    original_tokens = max(int(original_tokens), 0)
    optimized_tokens = max(int(optimized_tokens), 0)

    # Optimized prompt should never be considered
    # as saving more tokens than the original prompt.
    if optimized_tokens > original_tokens:
        optimized_tokens = original_tokens

    # Calculate saved tokens
    saved_tokens = original_tokens - optimized_tokens

    # Calculate percentage
    if original_tokens > 0:
        saving_percent = (
            saved_tokens / original_tokens
        ) * 100
    else:
        saving_percent = 0.0

    return {
        "saved_tokens": saved_tokens,
        "saving_percent": round(saving_percent, 2)
    }