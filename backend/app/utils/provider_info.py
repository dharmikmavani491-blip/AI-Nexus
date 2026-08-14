AI_PROVIDERS = {
    "GPT-5.5": {
        "company": "OpenAI",
        "context_window": 400000,
        "supports_images": True,
        "supports_code": True,
        "supports_reasoning": True,
        "supports_function_calling": True,
        "speed": "Fast",
        "cost": "Medium"
    },

    "Claude": {
        "company": "Anthropic",
        "context_window": 200000,
        "supports_images": True,
        "supports_code": True,
        "supports_reasoning": True,
        "supports_function_calling": True,
        "speed": "Medium",
        "cost": "Medium"
    },

    "Gemini": {
        "company": "Google",
        "context_window": 1000000,
        "supports_images": True,
        "supports_video": True,
        "supports_code": True,
        "supports_reasoning": True,
        "speed": "Fast",
        "cost": "Low"
    }
}