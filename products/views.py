from django.shortcuts import render
from .models import Product, Category


def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'index.html', {'products': products, 'categories': categories})


def category_products(request, id):
    category = Category.objects.get(id=id)
    products = Product.objects.filter(category=category)
    return render(request, 'shop.html', {'category': category, 'products': products})


def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'product.html', {'product': product})
