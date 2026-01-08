from django.shortcuts import render

def home(request):
    return render(request, 'index/home.html',{'title':1+2})

# Create your views here.


