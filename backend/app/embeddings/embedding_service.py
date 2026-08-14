from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Model is loaded lazily.
# This prevents application imports and pytest collection
# from requiring an immediate Hugging Face network request.

_model = None


def _get_model():
    """
    Load the embedding model only when it is actually needed.
    """
    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def create_embedding(text: str):
    """
    Convert text into a vector embedding.
    """
    model = _get_model()

    embedding = model.encode(text)

    return embedding.tolist()


def embedding_dimension():
    """
    Return embedding vector size.
    """
    model = _get_model()

    return model.get_sentence_embedding_dimension()