from django.shortcuts import render
from .models import Product
def home(request):
    obj=Product.objects.all()
    return render(request, 'index/home.html',{'title':1+2, 'products': obj})

# Create your views here.


