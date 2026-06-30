from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_products(request):
    return HttpResponse('Toyota Camry, Chevrolet Malibu, BMW X5, Mercedes-Benz C-Class, Kia K5')

def get_top_product(request):
    return HttpResponse('Kia K5')

