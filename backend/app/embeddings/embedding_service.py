import hashlib
import math


EMBEDDING_DIMENSION = 128


def create_embedding(text: str):
    """
    Create a lightweight deterministic embedding vector.

    This avoids loading PyTorch, CUDA, or a Transformer model,
    making the AI Nexus backend suitable for low-memory deployment.
    """
    if not isinstance(text, str):
        text = str(text)

    vector = [0.0] * EMBEDDING_DIMENSION

    words = text.lower().split()

    if not words:
        return vector

    for word in words:
        digest = hashlib.sha256(word.encode("utf-8")).digest()

        for i in range(0, len(digest), 4):
            value = int.from_bytes(
                digest[i:i + 4],
                byteorder="big",
                signed=False,
            )

            index = value % EMBEDDING_DIMENSION

            sign = 1.0 if (value % 2 == 0) else -1.0

            vector[index] += sign

    magnitude = math.sqrt(
        sum(value * value for value in vector)
    )

    if magnitude > 0:
        vector = [
            value / magnitude
            for value in vector
        ]

    return vector


def embedding_dimension():
    """
    Return embedding vector size.
    """
    return EMBEDDING_DIMENSION
