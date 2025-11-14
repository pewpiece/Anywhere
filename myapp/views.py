from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to Django on PythonAnywhere!</h1><p>This is a basic Django project ready for deployment.</p>")
