from typing import List

from app.services.base import BaseService


class EmbeddingService(BaseService):
    def __init__(self,):
        super().__init__()

    async def get_embedding(self, text: str) -> List[float]:
        """
            Return a list of floats representing the embedding
            of the input text.
        """

        emb = self._model.encode(text)
        return [float(x) for x in emb.tolist()]
