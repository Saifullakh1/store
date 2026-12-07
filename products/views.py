from django.shortcuts import render
from .models import Product, Category


def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'index.html', {'products': products, 'categories': categories})

def category_products(request, category_id):
    category = Category.objects.get(id=category_id)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()

    return render(request, 'index.html', {
        'products': products,
        'categories': categories,
        'selected_category': category
    })

def productinfo(request,product_id):
    product = Product.objects.get(id=product_id)
    return render(request,'productinfo.html',{'product':product})
