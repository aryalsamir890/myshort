from django.urls import path,include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import register,login,forgotpws

urlpatterns = [
    path('register/',register,name='register'),
    path("", include("djoser.urls")),       # register, activate, me, reset password
    path("", include("djoser.urls.jwt")),   # login, refresh, verify (tokens)
    path('login/',login,name="login"),
    path('forgotpws/',forgotpws,name="forgotpws"),
]