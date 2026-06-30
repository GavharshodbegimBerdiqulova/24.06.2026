from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_courses(request):
    return HttpResponse('Python, Django, JavaScript')

def get_top_course(request):
    return HttpResponse('Python')

