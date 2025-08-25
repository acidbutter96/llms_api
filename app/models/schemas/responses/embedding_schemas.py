from typing import List

from app.models.schemas.base_model import Base


class EmbeddingResponse(Base):
    embedding: List[float]


class BatchEmbeddingResponse(Base):
    embeddings: List[List[float]]
