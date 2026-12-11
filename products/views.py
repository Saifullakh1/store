from django.shortcuts import get_object_or_404, render
from .models import Product, Category, Company
import random


def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()[:6]
    companies = Company.objects.all()
    products_list = list(products)
    recoms = random.sample(products_list, k=min(2, len(products_list)))
    return render(request, 'index.html', {
        'products': products[:5],
        'categories': categories,
        'companies': companies,
        'recoms': recoms,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    related_products = Product.objects.none()
    if product.category:
        related_products = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:4]

    return render(request, 'product.html', {
        'product': product,
        'related_products': related_products,
    })


def list_shop(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    companies = Company.objects.all()
    return render(request, 'shop.html', {'products': products, 'categories': categories, 'companies': companies})


def company_detail(request, pk):
    company = get_object_or_404(Company, pk=pk)
    products = Product.objects.filter(company=company)
    categories = Category.objects.all()
    companies = Company.objects.all()
    return render(request, 'shop.html', {
        'company': company,
        'products': products,
        'categories': categories,
        'companies': companies,
    })


def search(request):
    q = request.GET['q']
    products = Product.objects.filter(title__icontains=q)
    return render(request, 'search_products.html', {'products': products})
