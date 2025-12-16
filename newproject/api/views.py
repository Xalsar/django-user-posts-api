from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from .models import User
from .serializer import UserSerializer
from .use_cases.get_users import GetUsers
from .use_cases.create_user import CreateUser
from .use_cases.get_user import GetUser
from .use_cases.delete_user import DeleteUser
from .use_cases.update_user import UpdateUser
from .use_cases.get_user_posts import GetUserPosts
from .use_cases.create_user_post import CreateUserPost
from .use_cases.delete_user_post import DeleteUserPost

@api_view(["GET", "POST", "DELETE"])
def users(request):
    if request.method == "GET":
        return GetUsers.execute()

    if request.method == "POST":
        return CreateUser.execute(request.data)

@api_view(["GET", "DELETE", "PUT"])        
def user(request, pk):
    if request.method == "GET":
        return GetUser.execute(pk)

    if request.method == "DELETE":
        return DeleteUser.execute(pk)

    if request.method == "PUT":
        return UpdateUser.execute(pk, request.data)
        
@api_view(["GET", "POST"])
def user_posts(request, pk):
    if request.method == "GET":
        return GetUserPosts.execute(pk)
    
    if request.method == "POST":
        return CreateUserPost.execute(pk, request.data)
    
@api_view(["DELETE"])
def user_post(request, user_pk, post_pk):
    if request.method == "DELETE":
        return DeleteUserPost.execute(user_pk, post_pk)
    