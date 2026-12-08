def cart_info(request):
    """Счётчики корзины и избранного для иконок в шапке на всех страницах."""
    cart = request.session.get('cart', {})
    favorites = request.session.get('favorites', [])
    return {
        'cart_count': sum(cart.values()),
        'favorites_count': len(favorites),
        'favorite_ids': favorites,
    }
