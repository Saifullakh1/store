from django.shortcuts import render, get_object_or_404
from .models import Category
from products.models import Product


def category_detail(request, id):
    category = get_object_or_404(Category, id=id)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()
    return render(request, 'shop.html', {
        'category': category,
        'products': products,
        'categories': categories,
    })
