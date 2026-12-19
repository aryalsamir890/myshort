from celery import shared_task
from django.core.cache import cache
from .models import url
from django.db.models import F

@shared_task
def click_count():
    for key in cache.keys('click:*'):
        value=cache.get(key)
        if not value:
            continue
        code=key.split(':')[1]
        url.objects.filter(code=code).update(clicks=F('clicks')+value)
        cache.incr(key,-value)