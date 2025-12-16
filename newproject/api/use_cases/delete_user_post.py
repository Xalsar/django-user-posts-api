from rest_framework.response import Response
from rest_framework import status
from ..models import Post

class DeleteUserPost:
    @staticmethod
    def execute(pk, post_pk):
        try:
            post = Post.objects.get(pk=post_pk, author=pk)
            post.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Post.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
