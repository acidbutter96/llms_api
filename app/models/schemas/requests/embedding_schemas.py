from typing import List

from app.models.schemas.base_model import Base


class EmbeddingRequest(Base):
    text: str


class BatchEmbeddingRequest(Base):
    texts: List[str]
