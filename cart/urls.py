from django.urls import path
from .views import cart_detail, cart_add, cart_update, cart_remove, cart_clear, favorites_list, favorite_toggle


urlpatterns = [
    path('cart/', cart_detail, name='cart'),
    path('cart/add/<int:pk>/', cart_add, name='cart_add'),
    path('cart/update/<int:pk>/', cart_update, name='cart_update'),
    path('cart/remove/<int:pk>/', cart_remove, name='cart_remove'),
    path('cart/clear/', cart_clear, name='cart_clear'),
    path('favorites/', favorites_list, name='favorites'),
    path('favorites/toggle/<int:pk>/', favorite_toggle, name='favorite_toggle'),
]
