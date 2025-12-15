from django.urls import path
from .views import users, user

urlpatterns = [
    path("users/", users, name="users"),
    path("users/<int:pk>", user, name="user"),
]