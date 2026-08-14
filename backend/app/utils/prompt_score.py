def score_prompt(task: str) -> dict:
    """
    Calculate a quality score for a prompt.
    """

    task_lower = task.lower()

    score = 0
    strengths = []
    missing = []
    suggestions = []

    # Prompt length
    if len(task.split()) >= 8:
        score += 20
        strengths.append("Prompt has a reasonable amount of detail.")
    else:
        missing.append("Detailed description")
        suggestions.append("Add more details about the task.")

    # Technologies
    technologies = [
        "python", "react", "java", "javascript",
        "html", "css", "fastapi", "django",
        "flask", "node", "sql"
    ]

    if any(word in task_lower for word in technologies):
        score += 20
        strengths.append("Technology is specified.")
    else:
        missing.append("Technology")
        suggestions.append("Mention the framework or programming language.")

    # Expected Output
    outputs = [
        "website",
        "api",
        "dashboard",
        "application",
        "model",
        "report"
    ]

    if any(word in task_lower for word in outputs):
        score += 20
        strengths.append("Expected output is mentioned.")
    else:
        missing.append("Expected Output")
        suggestions.append("Describe what should be produced.")

    # Constraints
    constraints = [
        "responsive",
        "secure",
        "fast",
        "optimized",
        "mobile",
        "production"
    ]

    if any(word in task_lower for word in constraints):
        score += 20
        strengths.append("Requirements are included.")
    else:
        missing.append("Constraints")
        suggestions.append("Mention performance or design requirements.")

    # Examples
    if "example" in task_lower:
        score += 20
        strengths.append("Examples are included.")
    else:
        missing.append("Examples")
        suggestions.append("Provide an example if possible.")

    return {
        "score": score,
        "strengths": strengths,
        "missing": missing,
        "suggestions": suggestions
    }