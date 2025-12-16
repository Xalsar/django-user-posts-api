from rest_framework.response import Response
from rest_framework import status
from ..models import User

class DeleteUser:
    @staticmethod
    def execute(pk):
        try:
            user = User.objects.get(pk=pk)
            user.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except User.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)