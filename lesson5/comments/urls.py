from django.urls import path
from .views import get_comments, get_top_comment

urlpatterns = [
    path('get-comments/', get_comments),
    path('top-comment/', get_top_comment),
]