import os

from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shortner.settings')

app = Celery('shortner')


app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()


app.conf.beat_schedule={
    "click-count": {
        'task': 'dashboard.tasks.click_count',
        'schedule': 10.0,
    }
}

