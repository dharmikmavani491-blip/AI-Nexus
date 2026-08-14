def estimate_tokens(task: str) -> dict:
    """
    Estimate input, output, and total tokens based on the task.
    """

    word_count = len(task.split())

    # Approximate input tokens (1 token ≈ 0.75 words)
    input_tokens = max(1, int(word_count / 0.75))

    # Estimate output tokens based on task size
    if word_count <= 10:
        estimated_output = 200
        complexity = "Easy"

    elif word_count <= 25:
        estimated_output = 450
        complexity = "Medium"

    elif word_count <= 50:
        estimated_output = 800
        complexity = "Hard"

    else:
        estimated_output = 1500
        complexity = "Very Hard"

    total = input_tokens + estimated_output

    return {
        "input": input_tokens,
        "estimated_output": estimated_output,
        "total": total,
        "complexity": complexity
    }