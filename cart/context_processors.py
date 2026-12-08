from .services import get_cart, get_favorites


def cart_info(request):
    return {
        'cart_count': sum(get_cart(request).values()),
        'favorite_ids': get_favorites(request),
        'favorites_count': len(get_favorites(request)),
    }
