from django.urls import path
from .views import get_users, get_top_user


urlpatterns = [
    path('users/', get_users),
    path('top_user', get_top_user)
]

