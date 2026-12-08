
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('product/<int:product_id>/', views.pr_deta, name='pr_deta'),
    path('favourites/', views.favourites, name='favourites'),
    path('favourites/toggle/<int:product_id>/', views.toggle_favourite, name='toggle_favourite'),
]
