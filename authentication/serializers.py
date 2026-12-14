from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

class register(serializers.ModelSerializer):
    password1=serializers.CharField(write_only=True, validators=[validate_password])
    password2=serializers.CharField(write_only=True)
    class meta:
        model=User
        fields=('email','password1','password2')

    def validate(self,attrs):
        if attrs["password1"]!=attrs["password2"]:
            raise serializers.ValidationError("pws didnot get matched!")
