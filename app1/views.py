from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def hompagesheet(request):
    return HttpResponse("hello word")
