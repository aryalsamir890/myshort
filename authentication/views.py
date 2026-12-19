from django.conf import settings
from django.shortcuts import render
from django.utils.text import slugify
from rest_framework import status
from rest_framework.response import Response

def register(request):
    return render(
        request,
        'register.html',
    )

def login(request):
    return render(
        request,
        'login.html',
    )

def activate(request,uid,token):
    return render(request,'emailconfirm.html')

def forgotpws(request):
    return render(request,'forgotpws.html')

def resetpws(request,uid,token):
    return render(request,'resetpws.html',{'uid':uid,'token':token})

