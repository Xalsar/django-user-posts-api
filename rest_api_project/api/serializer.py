from rest_framework import serializers
from .models import User, Post

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ("id", "title", "content", "author")

class UserSerializer(serializers.ModelSerializer):
    posts = PostSerializer(many=True, read_only=True) 

    class Meta:
        model = User
        fields = ("id", "name", "age", "posts")