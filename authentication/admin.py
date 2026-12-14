from django.contrib import admin
from .models import user

class useradmin(admin.ModelAdmin):
    list_display=['username','email','id']

admin.site.register(user,useradmin)
