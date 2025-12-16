from ..models import Post
from ..serializer import PostSerializer
from rest_framework.response import Response
from rest_framework import status

class CreateUserPost:
    @staticmethod
    def execute(user_id, post_data):
        post_data['author'] = user_id
        serializer = PostSerializer(data=post_data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)