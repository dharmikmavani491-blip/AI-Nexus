import re


def normalize_prompt(text: str) -> str:
    """
    Normalize phrases that are intentionally removed
    during prompt optimization.
    """

    text = text.lower().strip()

    # ==========================================
    # 1. Remove redundant endings
    # ==========================================

    removable_phrases = [
        r"\bin order to help me understand the topic\b",
        r"\bto help me understand the topic\b",
        r"\bto help me understand this topic\b",
        r"\bin order to understand the topic\b",
        r"\bto understand the topic\b",
        r"\bin order to solve this mathematics problem\b",
        r"\bto solve this mathematics problem\b",
        r"\bto help me solve this mathematics problem\b",
    ]

    for pattern in removable_phrases:
        text = re.sub(
            pattern,
            " ",
            text,
            flags=re.IGNORECASE,
        )

    # ==========================================
    # 2. Remove conversational prefixes
    # ==========================================

    prefixes = [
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

    for pattern in prefixes:
        text = re.sub(
            pattern,
            "",
            text,
            flags=re.IGNORECASE,
        )

    # ==========================================
    # 3. Normalize verbose phrases
    # ==========================================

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
        text = re.sub(
            pattern,
            replacement,
            text,
            flags=re.IGNORECASE,
        )

    # ==========================================
    # 4. Remove polite words
    # ==========================================

    text = re.sub(
        r"\bplease\b",
        "",
        text,
        flags=re.IGNORECASE,
    )

    text = re.sub(
        r"\bkindly\b",
        "",
        text,
        flags=re.IGNORECASE,
    )

    # ==========================================
    # 5. Normalize whitespace
    # ==========================================

    text = re.sub(
        r"\s+",
        " ",
        text,
    ).strip()

    return text


def extract_keywords(text: str) -> set[str]:
    """
    Extract meaningful keywords after applying
    the same removable-phrase rules used by
    the optimizer.
    """

    text = normalize_prompt(text)

    words = re.findall(
        r"\b[a-zA-Z0-9]+\b",
        text,
    )

    stop_words = {
        "the",
        "a",
        "an",
        "to",
        "of",
        "for",
        "and",
        "or",
        "is",
        "are",
        "be",
        "this",
        "that",
        "with",
        "you",
        "your",
        "i",
        "we",
        "it",
        "on",
        "as",
        "from",
        "in",
    }

    return {
        word
        for word in words
        if word not in stop_words
        and len(word) > 2
    }


def check_optimization_quality(
    original_prompt: str,
    optimized_prompt: str,
) -> dict:
    """
    Check whether important keywords from the original
    prompt are preserved after optimization.
    """

    original_keywords = extract_keywords(
        original_prompt
    )

    optimized_keywords = extract_keywords(
        optimized_prompt
    )

    if not original_keywords:
        return {
            "preserved": True,
            "score": 100.0,
            "missing_keywords": [],
        }

    missing_keywords = (
        original_keywords - optimized_keywords
    )

    preserved_keywords = (
        original_keywords & optimized_keywords
    )

    score = (
        len(preserved_keywords)
        / len(original_keywords)
    ) * 100

    return {
        "preserved": len(missing_keywords) == 0,
        "score": round(score, 2),
        "missing_keywords": sorted(
            missing_keywords
        ),
    }