from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def get_movies(request):
    return HttpResponse('Shum Bola, Abdullajon, Tilim Qursin, Qalb Ko\'zi, Poyma-Poy')

def get_top_movie(request):
    return HttpResponse('Tilim Qursin')

