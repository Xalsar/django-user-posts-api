from ..models import Post
from ..serializer import PostSerializer
from rest_framework.response import Response

class GetUserPosts:
    @staticmethod
    def execute(user_id):
        posts = Post.objects.filter(author_id=user_id)
        serialized_posts = PostSerializer(posts, many=True)
        return Response(serialized_posts.data)