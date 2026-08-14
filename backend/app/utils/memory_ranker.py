from difflib import SequenceMatcher


def similarity_score(text1: str, text2: str) -> float:
    """
    Returns similarity between two strings.
    Range: 0.0 - 1.0
    """

    return SequenceMatcher(
        None,
        text1.lower(),
        text2.lower()
    ).ratio()