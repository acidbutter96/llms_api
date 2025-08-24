from app.services import EmbeddingService


async def get_embedding_service() -> EmbeddingService:
    return EmbeddingService()
