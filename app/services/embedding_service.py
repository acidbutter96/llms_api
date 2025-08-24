from typing import List
from app.services.base import BaseService
from app.config import logger_api
from app.database.embedding_mongo_repository import EmbeddingMongoRepository


class EmbeddingService(BaseService):
    def __init__(self,):
        super().__init__()
        self._embedding_repo = EmbeddingMongoRepository()

    async def get_embedding(self, text: str) -> List[float]:
        """
            Return a list of floats representing the embedding
            of the input text.
            Also saves the embedding and text in MongoDB.
        """
        logger_api.info("Generating embedding for text: %s", text)
        emb = [float(x) for x in self._model.encode(text).tolist()]
        logger_api.info("Generated embedding of length %d", len(emb))

        self._embedding_repo.save_embedding(text, emb)

        return emb
