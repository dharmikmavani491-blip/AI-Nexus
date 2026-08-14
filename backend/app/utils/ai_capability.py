def get_ai_capabilities():

    return [

        {
            "model": "GPT-5.5",
            "coding": 98,
            "reasoning": 98,
            "mathematics": 97,
            "writing": 95,
            "research": 94,
            "vision": 95,
            "tool_use": 99,
            "speed": 93,
            "context_window": "400K",
            "strengths": [
                "Programming",
                "Debugging",
                "Agent Workflows",
                "Reasoning"
            ],
            "weaknesses": [
                "Higher cost"
            ]
        },

        {
            "model": "Claude",
            "coding": 94,
            "reasoning": 99,
            "mathematics": 95,
            "writing": 99,
            "research": 98,
            "vision": 90,
            "tool_use": 92,
            "speed": 90,
            "context_window": "200K",
            "strengths": [
                "Writing",
                "Documentation",
                "Long Context"
            ],
            "weaknesses": [
                "Slightly slower"
            ]
        },

        {
            "model": "Gemini",
            "coding": 91,
            "reasoning": 92,
            "mathematics": 91,
            "writing": 90,
            "research": 95,
            "vision": 99,
            "tool_use": 91,
            "speed": 97,
            "context_window": "1M",
            "strengths": [
                "Vision",
                "Large Context",
                "Fast Responses"
            ],
            "weaknesses": [
                "Programming quality"
            ]
        },

        {
            "model": "DeepSeek",
            "coding": 96,
            "reasoning": 91,
            "mathematics": 95,
            "writing": 87,
            "research": 89,
            "vision": 82,
            "tool_use": 88,
            "speed": 95,
            "context_window": "128K",
            "strengths": [
                "Coding",
                "Mathematics",
                "Low Cost"
            ],
            "weaknesses": [
                "Writing"
            ]
        }

    ]