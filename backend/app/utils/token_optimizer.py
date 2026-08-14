import re


def optimize_prompt(
    task: str,
    category: str,
    difficulty: str,
) -> str:
    """
    Optimize a prompt by removing unnecessary conversational
    and redundant wording while preserving the core intent.
    """

    if not task:
        return ""

    optimized = task.strip()

    # ==========================================================
    # 1. Remove redundant intent endings
    # ==========================================================

    redundant_endings = [
        r"\s+in order to help me understand (?:the|this) topic[?.!]*$",
        r"\s+to help me understand (?:the|this) topic[?.!]*$",
        r"\s+to help me understand immunity[?.!]*$",
        r"\s+in order to understand (?:the|this) topic[?.!]*$",
        r"\s+to understand (?:the|this) topic[?.!]*$",

        r"\s+in order to solve this mathematics problem[?.!]*$",
        r"\s+to solve this mathematics problem[?.!]*$",
        r"\s+to help me solve this mathematics problem[?.!]*$",
    ]

    for pattern in redundant_endings:
        optimized = re.sub(
            pattern,
            "",
            optimized,
            flags=re.IGNORECASE,
        )

    # ==========================================================
    # 2. Remove conversational prefixes
    # ==========================================================

    prefix_patterns = [
        r"^can you please\s+",
        r"^could you please\s+",
        r"^can you\s+",
        r"^could you\s+",
        r"^would you please\s+",
        r"^would you\s+",
        r"^please\s+",
        r"^i want you to\s+",
        r"^i would like you to\s+",
        r"^help me to\s+",
        r"^help me\s+",
    ]

    for pattern in prefix_patterns:
        optimized = re.sub(
            pattern,
            "",
            optimized,
            flags=re.IGNORECASE,
        )

    # ==========================================================
    # 3. Replace verbose phrases
    # ==========================================================

    replacements = {
        r"\bin order to\b": "to",
        r"\bfor the purpose of\b": "for",
        r"\bwith the goal of\b": "to",
        r"\bwith the aim of\b": "to",
        r"\bthat is able to\b": "that can",
        r"\bwhich is able to\b": "that can",
        r"\ba program that can\b": "a program to",
        r"\bhelp me to\b": "",
        r"\bhelp me\b": "",
    }

    for pattern, replacement in replacements.items():
        optimized = re.sub(
            pattern,
            replacement,
            optimized,
            flags=re.IGNORECASE,
        )

    # ==========================================================
    # 4. Grammar corrections
    # ==========================================================

    grammar_replacements = {
        r"\bto explaining\b": "to explain",
        r"\bto increasing\b": "to increase",
        r"\bto understanding\b": "to understand",
        r"\bto managing\b": "to manage",
        r"\bto writing\b": "to write",
        r"\bto creating\b": "to create",
        r"\bto analyzing\b": "to analyze",
        r"\bto calculating\b": "to calculate",
    }

    for pattern, replacement in grammar_replacements.items():
        optimized = re.sub(
            pattern,
            replacement,
            optimized,
            flags=re.IGNORECASE,
        )

    # ==========================================================
    # 5. Remove polite words
    # ==========================================================

    optimized = re.sub(
        r"\bplease\b",
        "",
        optimized,
        flags=re.IGNORECASE,
    )

    optimized = re.sub(
        r"\bkindly\b",
        "",
        optimized,
        flags=re.IGNORECASE,
    )

    # ==========================================================
    # 6. Remove punctuation temporarily
    # ==========================================================

    optimized = optimized.strip()

    # ==========================================================
    # 7. Clean whitespace
    # ==========================================================

    optimized = re.sub(
        r"\s+",
        " ",
        optimized,
    ).strip()

    # ==========================================================
    # 8. Clean duplicated punctuation
    # ==========================================================

    optimized = re.sub(
        r"[?.!]+$",
        "",
        optimized,
    ).strip()

    # ==========================================================
    # 9. Add final period
    # ==========================================================

    if optimized:
        optimized += "."

    # ==========================================================
    # 10. Capitalize first character
    # ==========================================================

    if optimized:
        optimized = (
            optimized[0].upper()
            + optimized[1:]
        )

    return optimized