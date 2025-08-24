from fastapi import APIRouter

from app.schemas import EmbeddingRequest, EmbeddingResponse
from app.services.embedding_service import get_embedding


router = APIRouter(
    tags=["text embedding"],
    responses={404: {"description": "Not Found"}},
    
)


@router.post("/embed", response_model=EmbeddingResponse)
async def embed(req: EmbeddingRequest):
    """Recebe um texto e retorna o embedding como lista de floats."""
    vec = await get_embedding(req.text)
    return EmbeddingResponse(embedding=vec)