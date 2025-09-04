from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def hello(request):
    return HttpResponse("hello world")
def homePage(request):
    print(request.method)
    return render(request,"index.html")