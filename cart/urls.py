from django.urls import path
from .views import (
    cart_add, cart_detail, cart_remove, cart_update,
    favorite_toggle, favorites_list,
)


urlpatterns = [
    path('cart/', cart_detail, name='cart_detail'),
    path('cart/add/<int:pk>/', cart_add, name='cart_add'),
    path('cart/update/<int:pk>/', cart_update, name='cart_update'),
    path('cart/remove/<int:pk>/', cart_remove, name='cart_remove'),
    path('favorites/', favorites_list, name='favorites_list'),
    path('favorites/toggle/<int:pk>/', favorite_toggle, name='favorite_toggle'),
]
