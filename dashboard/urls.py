from django.urls import path
from .views import home,shorturlview

urlpatterns = [

    path('',home,name="home"),
    path('shorturl/',shorturlview.as_view(),name="shorturl"),
]