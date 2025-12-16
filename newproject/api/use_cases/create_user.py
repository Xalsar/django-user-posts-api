from rest_framework.response import Response
from rest_framework import status
from ..serializer import UserSerializer

class CreateUser:
    @staticmethod
    def execute(data):
        serialized_user = UserSerializer(data=data)
        if serialized_user.is_valid():
            serialized_user.save()
            return Response(serialized_user.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serialized_user.errors, status=status.HTTP_400_BAD_REQUEST)