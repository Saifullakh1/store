from django.shortcuts import get_object_or_404, render
from products.models import Product
from categories.models import Category
from .models import Company

# Create your views here.


def company_detail(request, pk):
    company = get_object_or_404(Company, pk=pk)
    products = Product.objects.filter(company=company)
    categories = Category.objects.all()

    return render(request, 'company.html', {
        'company': company,
        'products': products,
        'categories': categories,
    })