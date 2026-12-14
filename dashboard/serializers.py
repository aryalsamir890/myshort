from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import url

class urlserializer(serializers.ModelSerializer):
    class Meta:
        model=url
        fields='__all__'
        