import io
import matplotlib.pyplot as plt
import numpy as np

from fastapi import APIRouter
from sklearn.decomposition import PCA
from fastapi.responses import StreamingResponse

from app.database.embedding_mongo_repository import EmbeddingMongoRepository


router = APIRouter(
    prefix="/embeddings",
)


@router.get("/plot2d")
def plot_embeddings_2d():
    repo = EmbeddingMongoRepository()
    docs = list(
        repo.collection.find({}, {"embedding": 1, "text": 1, "_id": 0})
    )
    if not docs:
        return {"error": "Nenhum embedding encontrado."}
    embeddings = np.array([doc["embedding"] for doc in docs])
    texts = [doc["text"] for doc in docs]

    pca = PCA(n_components=2)
    reduced = pca.fit_transform(embeddings)

    plt.figure(figsize=(10, 8))
    plt.scatter(reduced[:, 0], reduced[:, 1], alpha=0.7)
    for i, txt in enumerate(texts):
        plt.annotate(txt[:20], (reduced[i, 0], reduced[i, 1]), fontsize=8)
    plt.title("Embeddings 2D (PCA)")
    plt.xlabel("PC1")
    plt.ylabel("PC2")
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    plt.close()

    return StreamingResponse(buf, media_type="image/png")
