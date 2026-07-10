from celery_app import celery
from celery.schedules import crontab

# Create Flask app once
from flask_app import flask_app

# Register task modules AFTER Flask app exists
import tasks.reminder_tasks
import tasks.report_tasks
import tasks.export_tasks

celery.conf.beat_schedule = {

    "daily-reminder": {

        "task": "tasks.daily_trek_reminder",

        "schedule": crontab(
            hour=21,
            minute=26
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