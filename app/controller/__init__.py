from fastapi import APIRouter
from app.controller import text_embedding

router = APIRouter(
    prefix="/controller",
    tags=["controller"],
    responses={404: {"description": "Not Found"}}
)

router.include_router(
    text_embedding.router,
    tags=["text embedding"],
)


__all__ = [
    "router",
]
