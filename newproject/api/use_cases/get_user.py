from rest_framework.response import Response
from rest_framework import status
from ..models import User
from ..serializer import UserSerializer

class GetUser:
    @staticmethod
    def execute(pk):
        try:
            user = User.objects.get(pk=pk)
            serialized_user = UserSerializer(user)
            return Response(serialized_user.data)
        except User.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)