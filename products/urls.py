from django.urls import path
from .views import index, product_detail, cart, favorites

urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('cart/', cart, name='cart'),
    path('favorites/', favorites, name='favorites'),
]