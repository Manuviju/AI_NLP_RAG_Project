from sentence_transformers import SentenceTransformer
import numpy as np
from app.config import settings

_model = None

def get_embedding_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(settings.EMBEDDING_MODEL)
    return _model

def embed_texts(texts):
    model = get_embedding_model()
    return model.encode(texts, convert_to_numpy=True, show_progress_bar=False)
