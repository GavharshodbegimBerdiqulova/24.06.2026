from django.urls import path
from .views import get_accounts, get_top_account

urlpatterns = [
    path('get-accounts/', get_accounts),
    path('top-account/', get_top_account),
]