from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_actors(request):
    return HttpResponse('Alisher Uzoqov, Adiz Rajabov, Rustam Sagdullayev, Yigitali Mamajonov, Sevara Soliyeva')

def get_top_actor(request):
    return HttpResponse('Alisher Uzoqov')


