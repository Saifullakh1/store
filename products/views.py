from django.shortcuts import render
from .models import Product, Category


def index(request):
    products = Product.objects.select_related('category').order_by('-id')
    categories = Category.objects.all()
    return render(request, 'index.html', {'products': products, 'categories': categories})
