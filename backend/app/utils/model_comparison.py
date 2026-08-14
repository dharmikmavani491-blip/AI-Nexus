from app.utils.ai_capability import get_ai_capabilities


def compare_models(category: str):
    """
    Compare AI models using their capability profiles.

    The category determines which capability is most important.
    """

    category = category.strip().lower()

    capability_priority = {
        "programming": "coding",
        "machine learning": "coding",
        "artificial intelligence": "reasoning",
        "mathematics": "mathematics",
        "data science": "research",
        "research": "research",
        "writing": "writing",
        "full stack development": "coding",
        "general": "reasoning",
    }

    priority = capability_priority.get(
        category,
        "reasoning"
    )

    models = get_ai_capabilities()

    results = []

    for model in models:

        score = model.get(priority, 0)

        results.append({
            "name": model["model"],
            "score": score,
            "strength": ", ".join(model["strengths"]),
            "estimated_cost": (
                "Low"
                if model["model"] in ["Gemini", "DeepSeek"]
                else "Medium"
            ),
        })

    return sorted(
        results,
        key=lambda model: model["score"],
        reverse=True,
    )