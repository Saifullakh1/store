from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from products.models import Product
from .services import cart_items, get_cart, get_favorites, save_cart, save_favorites


def redirect_back(request, default='cart'):
    url = request.POST.get('next') or request.META.get('HTTP_REFERER')
    if url and url_has_allowed_host_and_scheme(url, allowed_hosts={request.get_host()}):
        return redirect(url)
    return redirect(default)


def parse_quantity(value, default=1):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def cart_detail(request):
    items, totals = cart_items(request)
    return render(request, 'cart.html', {'items': items, 'totals': totals})


@require_POST
def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if product.count <= 0:
        return redirect_back(request)

    cart = get_cart(request)
    quantity = cart.get(str(pk), 0) + max(parse_quantity(request.POST.get('quantity')), 1)
    cart[str(pk)] = min(quantity, product.count)
    save_cart(request, cart)
    return redirect_back(request)


@require_POST
def cart_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = get_cart(request)
    quantity = parse_quantity(request.POST.get('quantity'), 0)

    if quantity <= 0:
        cart.pop(str(pk), None)
    else:
        cart[str(pk)] = min(quantity, product.count)
    save_cart(request, cart)
    return redirect('cart')


@require_POST
def cart_remove(request, pk):
    cart = get_cart(request)
    cart.pop(str(pk), None)
    save_cart(request, cart)
    return redirect('cart')


@require_POST
def cart_clear(request):
    save_cart(request, {})
    return redirect('cart')


def favorites_list(request):
    products = Product.objects.filter(pk__in=get_favorites(request))
    return render(request, 'favorites.html', {'products': products})


@require_POST
def favorite_toggle(request, pk):
    get_object_or_404(Product, pk=pk)
    favorites = get_favorites(request)
    if pk in favorites:
        favorites.remove(pk)
    else:
        favorites.append(pk)
    save_favorites(request, favorites)
    return redirect_back(request, 'favorites')
