from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from products.models import Product


# Корзина хранится в сессии в виде словаря {"id товара": количество},
# избранное — в виде списка id товаров. Так не нужны новые модели и миграции.


def go_back(request):
    """Вернуть пользователя туда, откуда он нажал кнопку."""
    url = request.POST.get('next') or request.META.get('HTTP_REFERER')
    if url and url_has_allowed_host_and_scheme(url, allowed_hosts={request.get_host()}):
        return redirect(url)
    return redirect('cart_detail')


def cart_detail(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=list(cart.keys()))

    items = []
    total = 0
    for product in products:
        quantity = cart[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})

    return render(request, 'cart.html', {'items': items, 'total': total})


@require_POST
def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    try:
        quantity = max(1, int(request.POST.get('quantity', 1)))
    except ValueError:
        quantity = 1

    cart = request.session.get('cart', {})
    key = str(product.id)
    cart[key] = cart.get(key, 0) + quantity
    request.session['cart'] = cart
    return go_back(request)


@require_POST
def cart_decrease(request, pk):
    cart = request.session.get('cart', {})
    key = str(pk)
    if key in cart:
        if cart[key] > 1:
            cart[key] -= 1
        else:
            del cart[key]
    request.session['cart'] = cart
    return go_back(request)


@require_POST
def cart_remove(request, pk):
    cart = request.session.get('cart', {})
    cart.pop(str(pk), None)
    request.session['cart'] = cart
    return go_back(request)


def favorites(request):
    ids = request.session.get('favorites', [])
    products = Product.objects.filter(id__in=ids)
    return render(request, 'favorites.html', {'products': products})


@require_POST
def favorite_toggle(request, pk):
    product = get_object_or_404(Product, pk=pk)
    favorite_ids = request.session.get('favorites', [])
    if product.id in favorite_ids:
        favorite_ids.remove(product.id)
    else:
        favorite_ids.append(product.id)
    request.session['favorites'] = favorite_ids
    return go_back(request)
