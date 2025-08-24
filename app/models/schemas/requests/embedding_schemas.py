from app.models.schemas.base_model import Base


class EmbeddingRequest(Base):
    text: str
