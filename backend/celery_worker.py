from celery import Celery

celery = Celery(
    "trekking",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/1"
)

celery.conf.update(
    timezone="Asia/Kolkata",
    enable_utc=False
)

import tasks.reminder_tasks
import tasks.report_tasks
import tasks.export_tasks