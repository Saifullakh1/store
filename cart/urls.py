from django.urls import path
from .views import cart_add, cart_decrease, cart_detail, cart_remove, favorite_toggle, favorites


urlpatterns = [
    path('cart/', cart_detail, name='cart_detail'),
    path('cart/add/<int:pk>/', cart_add, name='cart_add'),
    path('cart/decrease/<int:pk>/', cart_decrease, name='cart_decrease'),
    path('cart/remove/<int:pk>/', cart_remove, name='cart_remove'),
    path('favorites/', favorites, name='favorites'),
    path('favorites/toggle/<int:pk>/', favorite_toggle, name='favorite_toggle'),
]
