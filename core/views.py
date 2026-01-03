from django.urls import path
from django.shortcuts import redirect

def home(request):
    return redirect("base:notes")