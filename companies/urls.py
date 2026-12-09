from django.urls import path
from .views import company_detail


urlpatterns = [
    path('company/<int:pk>/', company_detail, name='company_detail'),
]
