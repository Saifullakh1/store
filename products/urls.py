from django.urls import path
from .views import index, product_detail, list_shop, company_detail, search


urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('list/shop/', list_shop, name='list_shop'),
    path('company/<int:pk>/', company_detail, name='company_detail'),
    path('search/', search, name='search')
]
