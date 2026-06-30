from django.urls import path
from .views import get_posts, get_top_post

urlpatterns = [
    path('get-posts/', get_posts),
    path('top-post/', get_top_post),
]