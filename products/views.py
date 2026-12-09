from django.shortcuts import get_object_or_404, render, redirect
from .models import Product, Category, Company
import random
from django.core.mail import send_mail
from django.urls import reverse

PROMO_CODE = "NURS20"

def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()[:6]
    products_list = list(products)
    if products_list:
        recoms = random.choices(products_list, weights=[10] * len(products_list), k=2)
    else:
        recoms = []
    print("recoms", recoms)
    companies = Company.objects.all()
    return render(request, 'index.html', {'products': products[:5], 'categories': categories, 'recoms': recoms,'companies': companies })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    related_products = Product.objects.none()
    if product.category:
        related_products = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:4]

    return render(request, 'product.html', {
        'product': product,
        'related_products': related_products,
    })


def list_shop(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'shop.html', {'products': products, 'categories': categories})


def company_products(request, company_id):
    company = get_object_or_404(Company, id=company_id)
    products = Product.objects.filter(company=company)
    companies = Company.objects.all()
    return render(request, 'shop.html', {'companies': companies, 'products': products, 'companies': companies})


def subscribe_discount(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if email:
            send_mail(
                subject='Ваша 20% скидка от Нурсултана',
                message=f'Использвуя промокод: {PROMO_CODE} вы получите 20% скидку на вашы заказы',
                from_email=None,
                recipient_list=[email],
                fail_silently=False,
            )
            request.session['promo_code'] = PROMO_CODE
            request.session['discount_percent'] = 20
    referer = request.META.get('HTTP_REFERER')
    return redirect(referer or reverse('index'))