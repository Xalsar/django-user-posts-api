from rest_framework.response import Response
from rest_framework import status
from ..models import User
from ..serializer import UserSerializer

class UpdateUser:
    @staticmethod
    def execute(pk, data):
        try:
            user = User.objects.get(pk=pk)
            serialized_user = UserSerializer(user, data=data)
            if serialized_user.is_valid():
                serialized_user.save()
                return Response(serialized_user.data)
            return Response(serialized_user.errors, status=status.HTTP_400_BAD_REQUEST)
        except User.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)