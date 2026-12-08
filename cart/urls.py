from django.urls import path
from .views import (
    cart_view, add_to_cart, remove_from_cart,
    wishlist_view, add_to_wishlist, remove_from_wishlist,
)


urlpatterns = [
    path('cart/', cart_view, name='cart'),
    path('cart/add/<int:id>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:id>/', remove_from_cart, name='remove_from_cart'),
    path('wishlist/', wishlist_view, name='wishlist'),
    path('wishlist/add/<int:id>/', add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:id>/', remove_from_wishlist, name='remove_from_wishlist'),
]