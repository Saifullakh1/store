from products.models import Product


CART_KEY = 'cart'
FAVORITES_KEY = 'favorites'


def get_cart(request):
    return request.session.get(CART_KEY, {})


def save_cart(request, cart):
    request.session[CART_KEY] = cart
    request.session.modified = True


def get_favorites(request):
    return request.session.get(FAVORITES_KEY, [])


def save_favorites(request, favorites):
    request.session[FAVORITES_KEY] = favorites
    request.session.modified = True


def cart_items(request):
    cart = get_cart(request)
    products = Product.objects.filter(pk__in=[int(pk) for pk in cart])
    items = []
    totals = {}
    for product in products:
        quantity = cart[str(product.pk)]
        subtotal = product.price * quantity
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
        totals[product.currency] = totals.get(product.currency, 0) + subtotal
    return items, totals
