def recommend_ai(category: str, difficulty: str) -> dict:
    """
    Recommend the best AI model based on task category and difficulty.
    """

    # Programming
    if category == "Programming":
        return {
            "best_ai": "GPT-5.5",
            "alternatives": ["Claude", "Gemini"]
        }

    # Artificial Intelligence
    elif category == "Artificial Intelligence":
        return {
            "best_ai": "GPT-5.5",
            "alternatives": ["Claude", "Gemini"]
        }

    # Data Science
    elif category == "Data Science":
        return {
            "best_ai": "Claude",
            "alternatives": ["GPT-5.5", "Gemini"]
        }

    # Difficult general tasks
    elif difficulty in ["Hard", "Very Hard"]:
        return {
            "best_ai": "Claude",
            "alternatives": ["GPT-5.5", "Gemini"]
        }

    # Default
    return {
        "best_ai": "Gemini",
        "alternatives": ["GPT-5.5", "Claude"]
    }