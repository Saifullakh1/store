from django.shortcuts import get_object_or_404, render
from .models import Product, Category


def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'index.html', {'products': products, 'categories': categories})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    related_products = Product.objects.none()
    if product.category:
        related_products = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:4]

    return render(request, 'product.html', {
        'product': product,
        'related_products': related_products,
    })


def cart(request):
    return render(request, 'cart.html')


def favorites(request):
    return render(request, 'favorites.html')