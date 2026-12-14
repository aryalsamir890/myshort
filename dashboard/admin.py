from django.contrib import admin
from .models import url

class urladmin(admin.ModelAdmin):
    list_display=['owner','code','original_url','created_at']

admin.site.register(url,urladmin)