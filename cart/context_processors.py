def cart_counts(request):
    """Цифры на значках ♡ и сумки в шапке — доступны в каждом шаблоне."""
    return {
        'wishlist_count': sum(request.session.get('wishlist', {}).values()),
        'cart_count': sum(request.session.get('cart', {}).values()),
    }
