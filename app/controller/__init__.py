from fastapi import APIRouter
from app.controller import text_embedding, embedding_plot

router = APIRouter(
    prefix="/api"
)

router.include_router(
    text_embedding.router,
    prefix="/text-embedding",
    tags=["text embedding"],
)

router.include_router(
    embedding_plot.router,
    prefix="/embedding-plot",
    tags=["embedding plot"],
)


__all__ = [
    "router",
]
