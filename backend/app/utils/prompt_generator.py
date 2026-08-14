from app.models.prompt_template import PromptTemplate


def generate_prompts(task: str, category: str):

    prompts = []

    # ==========================================
    # Beginner Prompt
    # ==========================================

    prompts.append(
        PromptTemplate(
            title="Beginner Prompt",
            description="Simple and easy prompt for beginners.",
            prompt=(
                f"{task}\n\n"
                "Explain every step clearly.\n"
                "Use simple language.\n"
                "Include examples."
            )
        )
    )

    # ==========================================
    # Professional Prompt
    # ==========================================

    prompts.append(
        PromptTemplate(
            title="Professional Prompt",
            description="Production-ready prompt.",
            prompt=(
                f"You are an expert {category} engineer.\n\n"
                f"Task:\n{task}\n\n"
                "Requirements:\n"
                "- Follow industry best practices\n"
                "- Write modular and reusable code\n"
                "- Add comments\n"
                "- Handle errors\n"
                "- Optimize performance\n"
                "- Explain decisions\n\n"
                "Output:\n"
                "- Folder Structure\n"
                "- Complete Source Code\n"
                "- Installation Guide\n"
                "- Example Usage"
            )
        )
    )

    # ==========================================
    # GPT-5.5 Prompt
    # ==========================================

    prompts.append(
        PromptTemplate(
            title="GPT-5.5 Optimized",
            description="Optimized for GPT-5.5.",
            prompt=(
                "Think step-by-step.\n\n"
                f"Task:\n{task}\n\n"
                "Provide:\n"
                "1. Planning\n"
                "2. Architecture\n"
                "3. Implementation\n"
                "4. Testing\n"
                "5. Best Practices"
            )
        )
    )

    # ==========================================
    # Claude Prompt
    # ==========================================

    prompts.append(
        PromptTemplate(
            title="Claude Optimized",
            description="Optimized for Claude.",
            prompt=(
                f"{task}\n\n"
                "Provide detailed reasoning.\n"
                "Explain every design decision.\n"
                "Write comprehensive documentation.\n"
                "Use a structured approach."
            )
        )
    )

    # ==========================================
    # Gemini Prompt
    # ==========================================

    prompts.append(
        PromptTemplate(
            title="Gemini Optimized",
            description="Optimized for Gemini.",
            prompt=(
                f"{task}\n\n"
                "Generate a modern solution.\n"
                "Use the latest technologies.\n"
                "Optimize for speed and scalability.\n"
                "Provide diagrams if helpful."
            )
        )
    )

    return prompts