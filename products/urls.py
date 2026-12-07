from django.urls import path
from .views import index
from . import views

urlpatterns = [
    path('', index, name='index'),
    path('productinfo/<int:product_id>/', views.productinfo, name='productinfo'),
    path('category/<int:category_id>/', views.category_products, name='category_products'),
]
