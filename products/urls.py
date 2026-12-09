from django.urls import path
from .views import index, product_detail, list_shop, company_products, subscribe_discount


urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('list/shop/', list_shop, name='list_shop'),
    path('company/<int:company_id>/', company_products, name='company_products'),
    path('subscribe/', subscribe_discount, name='subscribe_discount'),
]
