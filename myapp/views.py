from django.shortcuts import render

# Create your views here.
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import*
from .serializers import*

class user_view(APIView):

    def get(self,request,id=None):
        if id:
            try:
                uid = user.objects.get(id=id)
                serializer = user_serializer(uid)

                return Response({'status':'success','data':serializer.data})
            except:
                return Response({'status':'Invalid..'})
        else:
            uid = user.objects.all()
            serializer = user_serializer(uid,many=True)

            return Response({'status':'success','data': serializer.data})
        
    def get(self, request,id=None):
        if id:
            try:
                uid = user.objects.get(id=id)
                serializer = user_serializer(uid)

                return Response({'status':'success','data':serializer.data})
            except:
                return Response({'status':'Invalid..'})
        else:
            uid = user.objects.all()
            serializer = user_serializer

    def post(self,request):
        serializer = user_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({'status':'success','data': serializer.data})
        else:
            return Response({'status':'Invalid data..'})

    def patch(self,request,id=None):
        try:
            uid = user.objects.get(id=id)
        except:
            return Response({'status':'success','data':serializer.data})
        
        serializer = user_serializer(uid,data=request.data,partial=True)

        if serializer.is_valid():
            serializer.save()

            return Response({'status':'success','data': serializer.data})
        else:
            return Response({'status':'Invalid data..'})

    def delete(self,request,id=None):
        if id:
            try:
                uid = user.objects.get(id=id).delete()

                return Response({'status': 'success',})
            except:
                return Response({'status': 'Invalid..'})
            
        else:
            return Response({'status': 'Invalid..'})
        
