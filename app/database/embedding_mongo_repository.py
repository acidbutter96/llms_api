from datetime import datetime
from typing import List

from app.database.mongo_client import MongoClient


class EmbeddingMongoRepository:
    def __init__(self):
        self.client = MongoClient()
        self.collection = self.client.db["embeddings"]

    async def save_embedding(self, text: str, embedding: list[float]):
        doc = {
            "text": text,
            "embedding": embedding,
            "created_at": datetime.now()
        }
        self.collection.insert_one(doc)

    async def save_batch_embeddings(
        self,
        texts: List[str],
        embeddings: List[List[float]],
    ):
        docs = [
            {
                "text": text,
                "embedding": embedding,
                "created_at": datetime.now()
            }
            for text, embedding in zip(texts, embeddings)
        ]
        self.collection.insert_many(docs)
