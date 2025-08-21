from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def hello(request):
    return HttpResponse("bonjour hello word")

def home(request):
    return render(request,'./home.html', {"name": "yvan cabrel"})  

# def test(request)