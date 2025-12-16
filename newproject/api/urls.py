from django.urls import path
from .views import users, user, user_posts

urlpatterns = [
    path("users/", users, name="users"),
    path("users/<int:pk>", user, name="user"),
    path("users/<int:pk>/posts", user_posts, name="user_posts"),
]