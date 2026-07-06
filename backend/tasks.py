from celery_config import celery


@celery.task
def add(x, y):

    print("Running Celery Task")

    return x + y