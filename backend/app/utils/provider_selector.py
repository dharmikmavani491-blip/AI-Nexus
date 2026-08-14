def select_provider(best_ai: str):

    providers = {

        "GPT-5.5": {
            "provider": "OpenAI",
            "model": "gpt-5.5",
            "reason": "Best overall performance for complex reasoning and coding tasks.",
            "context_window": 400000,
            "speed": "Fast",
            "cost": "High"
        },

        "Claude": {
            "provider": "Anthropic",
            "model": "Claude",
            "reason": "Excellent for long-context analysis, writing, and reasoning.",
            "context_window": 200000,
            "speed": "Fast",
            "cost": "Medium"
        },

        "Gemini": {
            "provider": "Google AI",
            "model": "Gemini",
            "reason": "Fast responses with generous free-tier availability.",
            "context_window": 1000000,
            "speed": "Very Fast",
            "cost": "Low"
        }

    }

    return providers.get(
        best_ai,
        providers["GPT-5.5"]
    )