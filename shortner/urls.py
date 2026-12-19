"""
URL configuration for shortner project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from authentication.views import activate,resetpws
from dashboard.views import redirectview


urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('authentication.urls')),
    path('home/', include('dashboard.urls')),
    path('<str:code>/',redirectview.as_view(),name='redirect'),
    path('activate/<str:uid>/<str:token>/',activate,name="activate"),
    path('password-reset/<str:uid>/<str:token>/',resetpws,name="resetpws"),
]
