from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Leave
from .serializers import LeaveSerializer

@api_view(['POST'])
def apply_leave(request):
    serializer=LeaveSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"Leave applied Succesfully"})
    return Response(serializer.errors)
