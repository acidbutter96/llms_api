from datetime import datetime
from app.database.mongo_client import MongoClient


class EmbeddingMongoRepository:
    def __init__(self):
        self.client = MongoClient()
        self.collection = self.client.db["embeddings"]

    def save_embedding(self, text: str, embedding: list[float]):
        doc = {
            "text": text,
            "embedding": embedding,
            "created_at": datetime.now()
        }
        self.collection.insert_one(doc)
