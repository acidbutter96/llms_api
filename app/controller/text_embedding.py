from fastapi import APIRouter, Depends

from app.config import logger_api
from app.models.schemas.requests import (
    BatchEmbeddingRequest,
    EmbeddingRequest,
)
from app.models.schemas.responses import (
    BatchEmbeddingResponse,
    EmbeddingResponse,
)
from app.dependencies import get_embedding_service
from app.services import EmbeddingService

router = APIRouter(
    tags=["text embedding"],
    responses={404: {"description": "Not Found"}},
)


@router.post(
    "/embed",
    response_model=EmbeddingResponse,
)
async def embed(
    req: EmbeddingRequest,
    embedding_service: EmbeddingService = Depends(get_embedding_service)
):
    """
        Description (in English): This is an async FastAPI endpoint handler
        for POST /embed. It receives an EmbeddingRequest (via body), obtains
        an EmbeddingService dependency with Depends(get_embedding_service),
        calls the service's async get_embedding method with req.text to
        compute an embedding vector, and returns an EmbeddingResponse
        containing that vector. The endpoint declares EmbeddingResponse
        as the response_model so FastAPI will validate/serialize the output.
    """
    logger_api.info("Generating embedding")

    vector = await embedding_service.get_embedding(req.text)
    return EmbeddingResponse(embedding=vector)


@router.post(
    "/embed/batch",
    response_model=BatchEmbeddingResponse,
)
async def embed_batch(
    req: BatchEmbeddingRequest,
    embedding_service: EmbeddingService = Depends(get_embedding_service),
):
    logger_api.info("Generating embeddings")

    vectors = await embedding_service.get_embeddings_in_batches(
        texts=req.texts,
    )

    return BatchEmbeddingResponse(embeddings=vectors)
