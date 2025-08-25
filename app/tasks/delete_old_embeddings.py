from datetime import datetime, timedelta
from app.database.embedding_mongo_repository import EmbeddingMongoRepository

from celery_app import celery_app


@celery_app.task
def delete_old_embeddings():
    repo = EmbeddingMongoRepository()
    threshold = datetime.now() - timedelta(hours=24)
    result = repo.collection.delete_many({"created_at": {"$lt": threshold}})
    return {"deleted_count": result.deleted_count}
