from django.urls import path
from .views import get_orders, create_order

urlpatterns = [
    path('all_order/', get_orders),
    path('create order/', create_order)
]

