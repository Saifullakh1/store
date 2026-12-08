from django.urls import path
from .views import (
    index,
    product_detail,
    cart,
    add_to_cart,
    add_to_favorites,
    favorites,
    remove_from_favorites,
)


urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('cart/add/<int:pk>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart, name='cart'),
    path('favorites/add/<int:pk>/', add_to_favorites, name='add_to_favorites'),
    path('favorites/', favorites, name='favorites'),
    path('favorites/remove/<int:pk>/', remove_from_favorites, name='remove_from_favorites'),
]
