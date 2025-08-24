from fastapi import APIRouter
from app.controller import text_embedding

router = APIRouter()

router.include_router(
    text_embedding.router,
    prefix="/text-embedding",
    tags=["text embedding"],
)


__all__ = [
    "router",
]
