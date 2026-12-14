from django.shortcuts import render,redirect
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView
from django.views.generic import TemplateView



def register(request):
    return render(request,'register.html')

def login(request):
    return render(request,'login.html')

def activate(request,uid,token):
    return render(request,'emailconfirm.html')

def forgotpws(request):
    return render(request,'forgotpws.html')

def resetpws(request,uid,token):
    return render(request,'resetpws.html',{'uid':uid,'token':token})

