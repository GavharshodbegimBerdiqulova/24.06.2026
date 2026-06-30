from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_teachers(request):
    return HttpResponse('Anvar Anvarov, Bekzod Bekzodov, Dilshod Dilshodov')

def get_top_teacher(request):
    return HttpResponse('Anvar Anvarov')