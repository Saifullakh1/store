from django.urls import path
from .views import category_detail
from .views import category_detail, shop


urlpatterns = [
    path('category/<int:pk>/', category_detail, name='category_detail'),
    path('shop/', shop, name='shop'),
]
