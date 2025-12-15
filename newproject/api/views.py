from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from .models import User
from .serializer import UserSerializer

@api_view(["GET", "POST", "DELETE"])
def users(request):
    if request.method == "GET":
        users = User.objects.all()
        serialized_users = UserSerializer(users, many=True)
        return Response(serialized_users.data)

    if request.method == "POST":
        serialized_user = UserSerializer(data=request.data)
        if serialized_user.is_valid():
            serialized_user.save()
            return Response(serialized_user.data)

@api_view(["DELETE", "PUT"])        
def user(request, pk):
    if request.method == "GET":
        try:
            user = User.objects.get(pk=pk)
            serialized_user = UserSerializer(user)
            return Response(serialized_user.data)
        except User.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "DELETE":
        user = User.objects.filter(pk=pk)
        user.delete()
        return Response(status=status.HTTP_200_OK)

    if request.method == "PUT":
        try:
            user = User.objects.get(pk=pk)

            serialized_user = UserSerializer(user, data=request.data)
            if serialized_user.is_valid():
                serialized_user.save()
                return Response(serialized_user.data)
            else:
                return Response(serialized_user.errors, status=status.HTTP_400_BAD_REQUEST)
        except User.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        