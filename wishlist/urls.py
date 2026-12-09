from django.urls import path
from .views import wishlist, add_to_wishlist, remove_from_wishlist

urlpatterns = [
    path('wishlist/', wishlist, name='wishlist'),
    path('wishlist/add/<int:pk>/', add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:pk>/', remove_from_wishlist, name='remove_from_wishlist'),
]