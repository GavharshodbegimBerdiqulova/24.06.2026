from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def get_orders(request):
    return HttpResponse("Barcha buyurtmalar ro'yxati")


def create_order(request):
    return HttpResponse("Yangi buyurtma yaratildi")

    