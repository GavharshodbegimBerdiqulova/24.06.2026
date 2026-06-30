from django.urls import path
from .views import get_actors, get_top_actor


urlpatterns = [
    path('actors/', get_actors),
    path('top_actor', get_top_actor)
]
