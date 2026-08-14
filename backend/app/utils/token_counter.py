import re


def count_tokens(text: str) -> int:
    """
    Estimate the number of tokens in a text.
    This is a lightweight approximation.
    """

    if not text:
        return 0

    # Split words and punctuation separately
    tokens = re.findall(r"\w+|[^\w\s]", text, re.UNICODE)

    return len(tokens)