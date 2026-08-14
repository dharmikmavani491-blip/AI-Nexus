def estimate_quality(
        prompt_score: int,
        response_score: int,
        complexity: str,
        model_capability: int
):

    factors = []
    improvements = []

    score = 0


    # Prompt Quality
    score += prompt_score * 0.25

    if prompt_score >= 80:
        factors.append("High quality prompt structure.")
    else:
        improvements.append(
            "Improve prompt clarity and add more context."
        )


    # Response Validation
    score += response_score * 0.35

    if response_score >= 80:
        factors.append(
            "Response satisfies validation checks."
        )
    else:
        improvements.append(
            "Improve response completeness."
        )


    # Complexity Handling

    if complexity == "high":
        score += 20
        factors.append(
            "Advanced reasoning task detected."
        )

    elif complexity == "medium":
        score += 15

    else:
        score += 10


    # Model Capability

    score += model_capability * 0.2


    score = int(min(score,100))


    if score >= 85:
        confidence = "Excellent"

    elif score >= 70:
        confidence = "Good"

    elif score >= 50:
        confidence = "Average"

    else:
        confidence = "Poor"


    return {
        "quality_score": score,
        "confidence": confidence,
        "factors": factors,
        "improvements": improvements
    }