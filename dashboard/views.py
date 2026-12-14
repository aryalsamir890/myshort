from django.shortcuts import render
from rest_framework.views import APIView
from authentication.models import user
from .models import url
import secrets
import string
from rest_framework.response import Response
from .serializers import urlserializer

def home(request):
    return render(request,"home.html")

class shorturlview(APIView):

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

        



