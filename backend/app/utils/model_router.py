from app.utils.model_comparison import compare_models


def route_model(category: str, difficulty: str):
    """
    Select the best AI model using one unified scoring system.

    The router considers:
    - task category
    - task difficulty
    - model base score
    """

    models = compare_models(category)

    if not models:
        return {
            "best_model": None,
            "ranking": [],
            "reason": "No models available for this category."
        }

    difficulty = difficulty.strip().lower()

    # Model-specific difficulty adjustments.
    difficulty_bonus = {
        "easy": {
            "GPT-5.5": 0,
            "Claude": 0,
            "Gemini": 1,
        },

        "medium": {
            "GPT-5.5": 2,
            "Claude": 3,
            "Gemini": 1,
        },

        "hard": {
            "GPT-5.5": 4,
            "Claude": 5,
            "Gemini": 2,
        },

        "very hard": {
            "GPT-5.5": 5,
            "Claude": 6,
            "Gemini": 2,
        },
    }

    bonuses = difficulty_bonus.get(
        difficulty,
        difficulty_bonus["medium"]
    )

    ranked_models = []

    for model in models:

        model_name = model["name"]

        bonus = bonuses.get(model_name, 0)

        adjusted_score = min(
            model["score"] + bonus,
            100
        )

        ranked_models.append({
            **model,
            "base_score": model["score"],
            "difficulty_bonus": bonus,
            "score": adjusted_score,
        })

    ranked_models.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    best = ranked_models[0]

    return {
        "best_model": best,
        "ranking": ranked_models,
        "reason": (
            f"{best['name']} has the highest adjusted score "
            f"for {category} tasks at {difficulty.title()} difficulty."
        )
    }