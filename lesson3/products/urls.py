from django.urls import path
from .views import get_products, get_top_product

urlpatterns = [
    path('all_products/', get_products),
    path('top_product/', get_top_product)
]

