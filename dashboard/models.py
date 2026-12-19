from django.db import models
from authentication.models import user

class url(models.Model):
    owner=models.ForeignKey(user,on_delete=models.CASCADE)
    code=models.CharField(max_length=6)
    created_at=models.DateTimeField(auto_now_add=True)
    original_url=models.URLField(max_length=2050)
    is_active=models.BooleanField(default=True)
    clicks=models.PositiveIntegerField(default=0)
    
