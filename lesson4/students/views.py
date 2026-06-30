from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_students(request):
    return HttpResponse('Ali Aliyev, Vali Valiyev, Soli Soliyev')

def get_top_student(request):
    return HttpResponse('Ali Aliyev')