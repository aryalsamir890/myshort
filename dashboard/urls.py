from django.urls import path
from .views import home,shorturlview,sample,yourlinkview,qrcodeview

urlpatterns = [
    path('',home,name="home"),
    path('shorturl/',shorturlview.as_view(),name="shorturl"),
    path('your_links/',yourlinkview.as_view(),name="yourlink"),
    path("your_links/<str:code>/", yourlinkview.as_view(), name="yourlink"),
    path('links/',sample,name='links'),
    path('qr/<str:code>/',qrcodeview.as_view(),name='qrcode')
]