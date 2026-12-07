from django.urls import path
from . import views

urlpatterns = [
    path('product/<int:product_id>/', views.pr_deta, name='pr_deta'),
]