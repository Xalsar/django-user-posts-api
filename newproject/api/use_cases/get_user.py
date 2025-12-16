from rest_framework.response import Response
from rest_framework import status
from ..models import User
from ..serializer import PostSerializer, UserSerializer

class GetUser:
    @staticmethod
    def execute(pk):
        try:
            user = User.objects.get(pk=pk)
            posts = user.posts.all()
            serialized_user = UserSerializer(user)
            serialized_data = serialized_user.data
            serialized_data["posts"] = PostSerializer(posts, many=True).data
            return Response(serialized_data)
        except User.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)