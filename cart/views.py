from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from products.models import Product
from .cart import Cart, Favorites


def _back(request, fallback='cart_detail'):
    return redirect(request.META.get('HTTP_REFERER') or fallback)


def cart_detail(request):
    cart = Cart(request)
    items = list(cart.items())

    totals = {}
    for item in items:
        currency = item['product'].currency
        totals[currency] = totals.get(currency, 0) + item['subtotal']

    return render(request, 'cart.html', {
        'items': items,
        'totals': totals,
        'items_count': len(cart),
    })


@require_POST
def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except ValueError:
        quantity = 1
    Cart(request).add(product, max(quantity, 1))
    if request.POST.get('buy_now'):
        return redirect('cart_detail')
    return _back(request)


@require_POST
def cart_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except ValueError:
        quantity = 1
    Cart(request).update(product, quantity)
    return redirect('cart_detail')


@require_POST
def cart_remove(request, pk):
    product = get_object_or_404(Product, pk=pk)
    Cart(request).remove(product)
    return redirect('cart_detail')


def favorites_list(request):
    return render(request, 'favorites.html', {
        'products': Favorites(request).products(),
    })


@require_POST
def favorite_toggle(request, pk):
    product = get_object_or_404(Product, pk=pk)
    Favorites(request).toggle(product)
    return _back(request, 'favorites_list')
