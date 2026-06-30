from django.urls import path
from .views import get_movies, get_top_movie


urlpatterns = [
    path('movies/', get_movies),
    path('top_movie', get_top_movie)
]