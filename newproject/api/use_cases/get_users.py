from rest_framework.response import Response
from ..models import User
from ..serializer import UserSerializer

class GetUsers:
    @staticmethod
    def execute():
        users = User.objects.all()
        serialized_users = UserSerializer(users, many=True)
        return Response(serialized_users.data)