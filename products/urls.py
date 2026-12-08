from django.urls import path
from .views import index, cart, wishlist


urlpatterns = [
    path('', index, name='index'),
    path('index.html', index),
    path('cart/', cart, name='cart'),
    path('cart.html', cart),
    path('wishlist/', wishlist, name='wishlist'),
    path('wishlist.html', wishlist),
]