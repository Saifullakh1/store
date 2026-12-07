from django.urls import path
from .views import index, products_detail


urlpatterns = [
    path('', index, name='index'),
    path('product/<int:id>/', products_detail, name='product_detail'),
]