from app.models.decision import Decision


def make_decision(category, difficulty):
    if category == "Coding":
        return Decision(
            recommended_model="GPT-5.5",
            confidence=98,
            reason="Best coding accuracy",
            estimated_cost="Medium",
            estimated_speed="Fast"
        )

    if category == "Research":
        return Decision(
            recommended_model="Claude",
            confidence=96,
            reason="Excellent long-context reasoning",
            estimated_cost="Medium",
            estimated_speed="Medium"
        )

    return Decision(
        recommended_model="Gemini",
        confidence=94,
        reason="Fast and inexpensive",
        estimated_cost="Low",
        estimated_speed="Very Fast"
    )