from celery import Celery


celery = Celery(
    "trekking",

    broker="redis://localhost:6379/0",

    backend="redis://localhost:6379/1",

    include=["tasks"]
)


celery.conf.update(

    timezone="Asia/Kolkata",

    enable_utc=False
)