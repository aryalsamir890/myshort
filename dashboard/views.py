from django.shortcuts import render
from rest_framework.views import APIView
from authentication.models import user
from django.shortcuts import redirect
from .models import url
import secrets
from django.core.cache import cache
import io
import qrcode
from django.db.models import F
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.exceptions import NotFound
import string
from django.http import JsonResponse
from rest_framework.response import Response
from .serializers import urlserializer
from rest_framework.permissions import IsAuthenticated,AllowAny


def home(request):
    return render(request,"home.html")

def sample(request):
    return render(request,'yourlinks.html')

class qrcodeview(APIView):
    permission_classes = [AllowAny]
    throttle_classes = []

    def get(self, request, code):
        if not url.objects.filter(code=code, is_active=True).exists():
            raise NotFound("Link not found.")
        img = qrcode.make(request.build_absolute_uri(f"/{code}"))
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        return HttpResponse(buf.getvalue(), content_type="image/png")


class redirectview(APIView):
    throttle_classes = []
    def get(self,request,code):
        try:
            original_url = cache.get(code)
            
        except Exception:
            original_url = None

        if original_url is None:
            instance = url.objects.filter(code=code, is_active=True).first()
            if instance is None:
                return render(request, "error.html")
            original_url = instance.original_url

            try:
                cache.set(code, original_url, timeout=600)
            except Exception:
                pass
        try:
            cache.add('click:'+code,0,timeout=None)
            cache.incr('click:'+code)
        except Exception:
            url.objects.filter(code=code).update(clicks=F('clicks')+1)
        return redirect(original_url)

class shorturlview(APIView):
    permission_classes=[IsAuthenticated]

    def code_generator(self):
        characters=string.ascii_letters+string.digits
        while True:
            code=""
            for i in range(6):
                code+=secrets.choice(characters)
            if not url.objects.filter(code=code).exists():
                return code
                
    def post(self,request):
        serializer=urlserializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(owner=request.user,code=self.code_generator())
        return Response(serializer.data,status=201)

class yourlinkview(APIView):
    throttle_classes = []
    permission_classes=[IsAuthenticated]
   
    def get(self,request):
        data=url.objects.filter(owner=request.user)
        serializer=urlserializer(data,many=True)
        return Response(serializer.data)

    def patch(self,request,code):
            value = request.data.get("active")
            url.objects.filter(code=code,owner=request.user).update(is_active=value)
            cache.delete(code)
            return Response({"active": value})
    
    def delete(self,request,code):
            instance=url.objects.filter(code=code,owner=request.user).first()
            if instance is None:
                return Response({"detail": "Link not found."}, status=404)
            instance.delete()
            cache.delete(code)
            return Response(status=204)


