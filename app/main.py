from fastapi import FastAPI
from app.schemas import EmbeddingRequest, EmbeddingResponse
from app.services.embedding_service import get_embedding

app = FastAPI(title="Embedding API")

@app.post("/embed", response_model=EmbeddingResponse)
async def embed(req: EmbeddingRequest):
    """Recebe um texto e retorna o embedding como lista de floats."""
    vec = await get_embedding(req.text)
    return EmbeddingResponse(embedding=vec)
