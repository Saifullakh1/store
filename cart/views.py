from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from products.models import Product
from .context_processors import cart_info


# Корзина хранится в сессии в виде словаря {"id товара": количество},
# избранное — в виде списка id товаров. Так не нужны новые модели и миграции.


def is_ajax(request):
    """Кнопку нажали через JavaScript (без перезагрузки страницы)?"""
    return request.headers.get('x-requested-with') == 'XMLHttpRequest'


def counts_json(request, **extra):
    """Ответ для JavaScript: новые цифры корзины и избранного."""
    info = cart_info(request)
    data = {'cart_count': info['cart_count'], 'favorites_count': info['favorites_count']}
    data.update(extra)
    return JsonResponse(data)


def go_back(request):
    """Вернуть пользователя туда, откуда он нажал кнопку."""
    url = request.POST.get('next') or request.META.get('HTTP_REFERER')
    if url and url_has_allowed_host_and_scheme(url, allowed_hosts={request.get_host()}):
        return redirect(url)
    return redirect('cart_detail')


def get_cart_items(request):
    """Товары из корзины со строчными суммами и общий итог."""
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=list(cart.keys()))

    items = []
    total = 0
    for product in products:
        quantity = cart[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
    return items, total


def cart_answer(request, product_id):
    """Ответ для JavaScript после кнопок корзины: новые цифры строки и итога."""
    items, total = get_cart_items(request)
    quantity = 0
    subtotal = 0
    for item in items:
        if item['product'].id == product_id:
            quantity = item['quantity']
            subtotal = item['subtotal']
    return counts_json(request, product_id=product_id, quantity=quantity, subtotal=subtotal, total=total)


def cart_detail(request):
    items, total = get_cart_items(request)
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
    if is_ajax(request):
        return cart_answer(request, product.id)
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
    if is_ajax(request):
        return cart_answer(request, pk)
    return go_back(request)


@require_POST
def cart_remove(request, pk):
    cart = request.session.get('cart', {})
    cart.pop(str(pk), None)
    request.session['cart'] = cart
    if is_ajax(request):
        return cart_answer(request, pk)
    return go_back(request)


@require_POST
def cart_clear(request):
    request.session['cart'] = {}
    if is_ajax(request):
        return counts_json(request, cleared=True)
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
    if is_ajax(request):
        return counts_json(request, in_favorites=product.id in favorite_ids)
    return go_back(request)


@require_POST
def favorites_clear(request):
    request.session['favorites'] = []
    if is_ajax(request):
        return counts_json(request, cleared=True)
    return go_back(request)
