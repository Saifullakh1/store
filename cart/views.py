from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from products.models import Product


# В сессии храним два словаря вида {"id товара": количество}:
#   "wishlist" — сердечко (кнопка Add to cart)
#   "cart"     — сумка    (кнопка Buy now)


def _add(request, key, pk):
    product = get_object_or_404(Product, pk=pk)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except ValueError:
        quantity = 1
    quantity = max(1, quantity)

    items = request.session.get(key, {})
    items[str(product.pk)] = items.get(str(product.pk), 0) + quantity
    request.session[key] = items


def _remove(request, key, pk):
    items = request.session.get(key, {})
    items.pop(str(pk), None)
    request.session[key] = items


def _get_items(request, key):
    data = request.session.get(key, {})
    products = Product.objects.filter(pk__in=data.keys())

    items = []
    total = 0
    for product in products:
        quantity = data[str(product.pk)]
        subtotal = product.price * quantity
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
        total += subtotal
    return items, total


@require_POST
def add_to_wishlist(request, pk):
    _add(request, 'wishlist', pk)
    return redirect('product_detail', pk=pk)


@require_POST
def add_to_cart(request, pk):
    _add(request, 'cart', pk)
    return redirect('cart')


@require_POST
def remove_from_wishlist(request, pk):
    _remove(request, 'wishlist', pk)
    return redirect('wishlist')


@require_POST
def remove_from_cart(request, pk):
    _remove(request, 'cart', pk)
    return redirect('cart')


def wishlist_view(request):
    items, total = _get_items(request, 'wishlist')
    return render(request, 'cart.html', {
        'items': items,
        'total': total,
        'title': 'Избранное',
        'kind': 'wishlist',
    })


def cart_view(request):
    items, total = _get_items(request, 'cart')
    return render(request, 'cart.html', {
        'items': items,
        'total': total,
        'title': 'Корзина',
        'kind': 'cart',
    })
