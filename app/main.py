from fastapi import FastAPI

from app.controller import router


app = FastAPI(title="Embedding API")

app.include_router(
    router=router,
)
