from rest_framework.response import Response
from ..models import User
from ..serializer import UserSerializer
from django.db.models import Prefetch
from ..models import Post

class GetUsers:
    @staticmethod
    def execute():
        users = User.objects.prefetch_related(
            Prefetch("posts", queryset=Post.objects.order_by("-id"))
        )        
        serialized_users = UserSerializer(users, many=True)
        return Response(serialized_users.data)