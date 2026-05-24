# from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Attendance
from .serializers import AttendanceSerializer


class AttendanceListCreateView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        attendance = Attendance.objects.all()

        serializer = AttendanceSerializer(
            attendance,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = AttendanceSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)