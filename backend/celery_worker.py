from celery_app import celery
from celery.schedules import crontab
from flask_app import flask_app
import tasks.reminder_tasks
import tasks.report_tasks
import tasks.export_tasks

celery.conf.beat_schedule = {

    "daily-reminder": {

        "task": "tasks.daily_trek_reminder",

        "schedule": crontab(
            hour=8,
            minute=0
        )

    },

    "monthly-admin-report": {

        "task": "tasks.monthly_admin_report",

        "schedule": crontab(
            day_of_month=1,
            hour=8,
            minute=0
        )

    }

}