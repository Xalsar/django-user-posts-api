from django.urls import path
from .views import user_post, users, user, user_posts

urlpatterns = [
    path("users/", users, name="users"),
    path("users/<int:pk>", user, name="user"),
    path("users/<int:pk>/posts", user_posts, name="user_posts"),
    path("users/<int:user_pk>/posts/<int:post_pk>", user_post, name="user_post"),
]