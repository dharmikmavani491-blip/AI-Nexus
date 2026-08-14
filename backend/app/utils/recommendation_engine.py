from app.utils.model_router import route_model


def recommendation_engine(category: str, difficulty: str):
    """
    Generate the final model recommendation using
    the same routing logic as the model router.
    """

    router = route_model(
        category=category,
        difficulty=difficulty,
    )

    best = router["best_model"]

    return {
        "best_model": best["name"],
        "confidence": best["score"],
        "reason": (
            f"{best['name']} has the highest capability score "
            f"for this task."
        ),
        "estimated_cost": best["estimated_cost"],
    }