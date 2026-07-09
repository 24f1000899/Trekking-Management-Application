from celery import Celery
from celery.schedules import crontab

celery = Celery(
    "trekking",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/1"
)

celery.conf.update(
    timezone="Asia/Kolkata",
    enable_utc=False
)