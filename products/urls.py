from django.urls import path
from .views import index, product_detail, toggle_favorite, add_to_cart, cart_view


urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('favorite/<int:pk>/', toggle_favorite, name='toggle_favorite'),
    path('cart/add/<int:pk>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart_view, name='cart'),
]
