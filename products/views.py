from django.shortcuts import render, get_object_or_404
from .models import Product, Category



def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'index.html', {'products': products, 'categories': categories})

def shop(request, category):
    selected_category = get_object_or_404(Category, id=category)
    products = Product.objects.filter(category=selected_category)
    return render(request, 'shop.html', {'products': products})