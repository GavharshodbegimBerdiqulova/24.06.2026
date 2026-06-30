from django.urls import path
from .views import get_teachers, get_top_teacher

urlpatterns = [
    path('get-teachers/', get_teachers),
    path('top-teacher/', get_top_teacher),
]