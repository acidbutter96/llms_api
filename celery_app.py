from celery import Celery
import os

BROKER = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")

celery_app = Celery("llms_tasks", broker=BROKER, backend=BACKEND)

# exemplo de task simples
@celery_app.task
def noop():
    return True
