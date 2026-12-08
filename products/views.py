from django.shortcuts import get_object_or_404, render, redirect
from .models import Product, Category, CartItem, Favorite


def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'index.html', {'products': products, 'categories': categories})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    is_favorite = Favorite.objects.filter(product=product).exists()

    related_products = Product.objects.none()
    if product.category:
        related_products = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:4]

    return render(request, 'product.html', {
        'product': product,
        'related_products': related_products,
        'is_favorite': is_favorite,
    })


def toggle_favorite(request, pk):
    product = get_object_or_404(Product, pk=pk)
    fav = Favorite.objects.filter(product=product)
    if fav.exists():
        fav.delete()
    else:
        Favorite.objects.create(product=product)
    return redirect(request.META.get('HTTP_REFERER', 'index'))


def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    qty = 1
    if request.method == 'POST':
        try:
            qty = max(1, int(request.POST.get('quantity', 1)))
        except (TypeError, ValueError):
            qty = 1

    item, created = CartItem.objects.get_or_create(product=product)
    if created:
        item.quantity = qty
    else:
        item.quantity += qty
    item.save()
    return redirect('cart')


def cart_view(request):
    items = CartItem.objects.select_related('product').all()
    return render(request, 'cart.html', {'items': items})