from typing import List

from app.config import logger_api
from app.database.embedding_mongo_repository import EmbeddingMongoRepository
from app.services.base import BaseService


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

        await self._embedding_repo.save_embedding(text, emb)

        return emb

    async def get_embeddings_in_batches(
        self,
        texts: List[str],
    ) -> List[List[float]]:
        """
            Generate embeddings for a list of texts in batches.
        """
        logger_api.info("Generating embeddings for batch of texts")

        embeddings: List[List[float]] = []

        batch_embeddings = self._model.encode(
            texts,
            show_progress_bar=True,
        )
        embeddings.extend([list(x) for x in batch_embeddings.tolist()])
        logger_api.info(
            "Generated embeddings of length %d", len(embeddings[0]),
        )

        if len(embeddings) == len(texts):
            await self._embedding_repo.save_batch_embeddings(texts, embeddings)
            return embeddings
