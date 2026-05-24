# from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Complaint
from .serializers import ComplaintSerializer

class ComplaintListCreateView(APIView):

    def get(self,request):
        complaints=Complaint.objects.all()
        serializer=CompliantSerializer(complaints,many=True)
        return Response(serializer.data)

    def post(self,request):

        serializer=ComplaintSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)
