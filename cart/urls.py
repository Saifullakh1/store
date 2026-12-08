from django.urls import path
from .views import (
    add_to_cart, add_to_wishlist, cart_view,
    remove_from_cart, remove_from_wishlist, wishlist_view,
)


urlpatterns = [
    path('cart/', cart_view, name='cart'),
    path('cart/add/<int:pk>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:pk>/', remove_from_cart, name='remove_from_cart'),
    path('wishlist/', wishlist_view, name='wishlist'),
    path('wishlist/add/<int:pk>/', add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:pk>/', remove_from_wishlist, name='remove_from_wishlist'),
]
