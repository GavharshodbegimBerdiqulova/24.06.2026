from django.urls import path
from .views import get_students, get_top_student

urlpatterns = [
    path('get-students/', get_students),
    path('top-student/', get_top_student),
]