from sentence_transformers import SentenceTransformer

from app.config import env


class BaseService:
    def __init__(self,):
        self._model = SentenceTransformer(env.SENTENCE_MODEL)
