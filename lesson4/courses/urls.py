from django.urls import path
from .views import get_courses, get_top_course

urlpatterns = [
    path('get-courses/', get_courses),
    path('top-course/', get_top_course),
]

