from celery import Celery
from celery.schedules import crontab
from app.core.config import settings

celery_app = Celery(
    "ecommerce_analytics",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=["app.tasks.analytics_tasks", "app.tasks.marketplace_tasks"],
)

# Configuration
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

# Periodics
celery_app.conf.beat_schedule = {
    "fetch-amazon-data-every-15-seconds": {
        "task": "app.tasks.marketplace_tasks.fetch_amazon_data",
        "schedule": 15.0,
        "args": (),
    },
    "fetch-shopify-data-every-30-seconds": {
        "task": "app.tasks.marketplace_tasks.fetch_shopify_data",
        "schedule": 30.0,
        "args": (),
    },
    "cleanup-old-data-daily": {
        "task": "app.tasks.analytics_tasks.cleanup_old_data",
        "schedule": crontab(hour=2, minute=0),
    },
}
