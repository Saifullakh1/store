from django.shortcuts import get_object_or_404, redirect, render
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

def add_to_cart(request, pk):
    if request.method == 'POST':
        product = get_object_or_404(Product, pk=pk)

        saved_cart = request.session.get('cart', {})
        product_id = str(product.pk)

        saved_cart[product_id] = saved_cart.get(product_id, 0) + 1
        request.session['cart'] = saved_cart

    return redirect('cart')

def cart(request):
    saved_cart = request.session.get('cart', {})
    cart_items = []
    totals_by_currency = {}
    total_items = 0

    for product_id, quantity in saved_cart.items():
        product = get_object_or_404(Product, pk=product_id)
        subtotal = product.price * quantity

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

        currency = product.currency
        totals_by_currency[currency] = totals_by_currency.get(currency, 0) + subtotal
        total_items += quantity

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'totals_by_currency': totals_by_currency,
        'total_items': total_items,
    })

def add_to_favorites(request, pk):
    if request.method == 'POST':
        product = get_object_or_404(Product, pk=pk)

        favorites = request.session.get('favorites', [])
        product_id = str(product.pk)

        if product_id not in favorites:
            favorites.append(product_id)
            request.session['favorites'] = favorites

    return redirect('favorites')


def favorites(request):
    favorite_ids = request.session.get('favorites', [])
    favorite_products = Product.objects.filter(pk__in=favorite_ids)

    return render(request, 'izbrannoye.html', {
        'favorite_products': favorite_products,
    })


def remove_from_favorites(request, pk):
    if request.method == 'POST':
        favorite_ids = request.session.get('favorites', [])
        product_id = str(pk)

        if product_id in favorite_ids:
            favorite_ids.remove(product_id)
            request.session['favorites'] = favorite_ids

    return redirect('favorites')
