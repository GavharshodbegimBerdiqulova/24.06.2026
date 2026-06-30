from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_posts(request):
    return HttpResponse('Python darsi, Django URL routing, REST API asoslari')

def get_top_post(request):
    return HttpResponse('Django URL routing')