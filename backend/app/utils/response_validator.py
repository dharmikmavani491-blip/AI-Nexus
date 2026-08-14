def validate_response(task: str, response: str):

    passed = []
    failed = []
    suggestions = []

    score = 100

    if len(response) < 100:
        score -= 20
        failed.append("Response is too short.")
        suggestions.append("Provide a more detailed answer.")
    else:
        passed.append("Adequate response length.")

    if "```" in response:
        passed.append("Contains code examples.")
    else:
        suggestions.append("Include code examples if applicable.")

    if "error" in response.lower():
        suggestions.append("Explain how to handle possible errors.")

    if "example" in response.lower():
        passed.append("Contains examples.")
    else:
        suggestions.append("Add practical examples.")

    if score < 0:
        score = 0

    return {
        "valid": score >= 70,
        "score": score,
        "passed_checks": passed,
        "failed_checks": failed,
        "suggestions": suggestions
    }