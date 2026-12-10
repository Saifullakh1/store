from django.shortcuts import get_object_or_404, render

from products.models import Product, Company
from .models import Category


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()
    companies = Company.objects.all()

    return render(request, 'shop.html', {
        'category': category,
        'products': products,
        'categories': categories,
        'companies': companies,
    })


def shop(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    return render(request, 'shop.html', {
        'products': products,
        'categories': categories,
    })