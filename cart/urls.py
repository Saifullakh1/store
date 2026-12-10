from django.urls import path
from .views import cart, add_to_cart, remove_from_cart, increase_amount, decrease_amount, subscribe

urlpatterns = [
    path('cart/', cart, name='cart'),
    path('cart/add/<int:pk>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:pk>/', remove_from_cart, name='remove_from_cart'),
    path('cart/increase/<int:pk>/', increase_amount, name='increase_amount'),
    path('cart/decrease/<int:pk>/', decrease_amount, name='decrease_amount'),
    path('subscribe/', subscribe, name='subscribe'),
]
