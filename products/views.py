from django.shortcuts import get_object_or_404, render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .models import Product, Category, Company, Subscriber

def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    companies = Company.objects.all()

    company_name = request.GET.get('company')
    if company_name:
        products = products.filter(title__icontains=company_name)

    return render(request, 'index.html', {
        'products': products,
        'categories': categories,
        'companies': companies,
    })


def subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            Subscriber.objects.get_or_create(email=email)
            request.session['has_discount'] = True
            send_mail(
                'Ваша скидка 20% в Sprylo',
                'Спасибо за подписку! Вы получили скидку 20% на заказ. Она уже применена в вашей корзине.',
                settings.DEFAULT_FROM_EMAIL,
                [email],
                fail_silently=False,
            )
    return redirect('index')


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