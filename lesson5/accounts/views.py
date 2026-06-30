from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_accounts(request):
    return HttpResponse('Ali, Vali, Soli')

def get_top_account(request):
    return HttpResponse('Ali')