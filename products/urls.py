from django.urls import path
from .views import index, product_detail, list_shop


urlpatterns = [
    path('', index, name='index'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('list/shop/', list_shop, name='list_shop')
]
