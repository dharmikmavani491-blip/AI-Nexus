from typing import List


def compare_prompts(task: str, category: str) -> List[dict]:

    return [

        {
            "model": "GPT-5.5",
            "prompt": (
                f"You are an expert {category} assistant.\n\n"
                f"Task:\n{task}\n\n"
                "Think step by step.\n"
                "Write production-ready output.\n"
            )
        },

        {
            "model": "Claude",
            "prompt": (
                f"You are a senior {category} consultant.\n\n"
                f"Task:\n{task}\n\n"
                "Explain every decision.\n"
                "Focus on clarity.\n"
            )
        },

        {
            "model": "Gemini",
            "prompt": (
                f"Complete this {category} task:\n\n"
                f"{task}\n\n"
                "Use structured sections.\n"
                "Give examples.\n"
            )
        },

        {
            "model": "DeepSeek",
            "prompt": (
                f"Solve the following {category} problem:\n\n"
                f"{task}\n\n"
                "Optimize for code quality.\n"
            )
        },

        {
            "model": "Grok",
            "prompt": (
                f"Analyze and solve:\n\n"
                f"{task}\n\n"
                "Be concise and practical."
            )
        }

    ]