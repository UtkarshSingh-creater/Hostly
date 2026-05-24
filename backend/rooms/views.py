# from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Room
from .serializers import RoomSerializer

class RoomListCreateView(APIView):

    def get(self,request):
        rooms=Room.objects.all()
        serializer=RoomSerializer(rooms,many=True)
        return Response(serializer.data)

    def post(self,request):

        serializer=RoomSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)