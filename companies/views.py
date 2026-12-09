from django.shortcuts import get_object_or_404, render

from categories.models import Category
from products.models import Product
from .models import Company


def company_detail(request, pk):
    company = get_object_or_404(Company, pk=pk)
    products = Product.objects.filter(company=company)
    categories = Category.objects.all()

    return render(request, 'shop.html', {
        'category': company,
        'products': products,
        'categories': categories,
        'is_company': True,
    })
