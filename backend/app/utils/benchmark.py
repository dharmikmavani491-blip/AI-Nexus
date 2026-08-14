def get_benchmark():

    return [

        {
            "model": "GPT-5.5",
            "coding": 98,
            "reasoning": 98,
            "math": 97,
            "writing": 95,
            "speed": 92,
            "cost": "Medium",
            "context_window": "400K"
        },

        {
            "model": "Claude",
            "coding": 94,
            "reasoning": 99,
            "math": 95,
            "writing": 99,
            "speed": 90,
            "cost": "Medium",
            "context_window": "200K"
        },

        {
            "model": "Gemini",
            "coding": 91,
            "reasoning": 92,
            "math": 91,
            "writing": 90,
            "speed": 97,
            "cost": "Low",
            "context_window": "1M"
        },

        {
            "model": "DeepSeek",
            "coding": 95,
            "reasoning": 91,
            "math": 92,
            "writing": 88,
            "speed": 94,
            "cost": "Very Low",
            "context_window": "128K"
        }

    ]