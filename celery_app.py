from celery import Celery
import os

BROKER = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")


celery_app = Celery("llms_tasks", broker=BROKER, backend=BACKEND)

# Celery Beat Schedule
celery_app.conf.beat_schedule = {
    "delete-old-embeddings-every-24h": {
        "task": "app.tasks.delete_old_embeddings.delete_old_embeddings",
        "schedule": 60 * 60 * 24,
    },
}


@celery_app.task
def noop():
    return True
