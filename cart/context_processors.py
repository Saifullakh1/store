from .cart import Cart, Favorites


def cart_info(request):
    """Счётчики корзины и избранного для шапки на каждой странице."""
    favorites = Favorites(request)
    return {
        'cart_count': len(Cart(request)),
        'favorites_count': len(favorites),
        'favorite_ids': favorites.ids,
    }
