from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_comments(request):
    return HttpResponse('Zo‘r post!, Juda foydali!, Rahmat!')

def get_top_comment(request):
    return HttpResponse('Juda foydali!')