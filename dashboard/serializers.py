from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import url

class urlserializer(serializers.ModelSerializer):
    class Meta:
        model=url
        fields = ["code", "original_url","clicks", "is_active", "created_at"]
        read_only_fields = ["code", "created_at",'clicks']
