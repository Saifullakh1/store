from django.shortcuts import render, get_object_or_404, redirect
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from .models import CartItem, Subscriber
from products.models import Product



def cart(request):
    cart_items = CartItem.objects.all()
    total = sum(item.product_link.price * item.amount for item in cart_items)

    subscriber = Subscriber.objects.order_by('-created_at').first()
    discount = subscriber.discount if subscriber else 0
    discount_sum = total * discount // 100
    final_total = total - discount_sum

    return render(request, 'cart.html', {
        'cartItems': cart_items,
        'total': total,
        'discount': discount,
        'discount_sum': discount_sum,
        'final_total': final_total,
    })


def subscribe(request):
    if request.method != 'POST':
        return redirect('index')

    email = request.POST.get('email', '').strip()
    try:
        validate_email(email)
    except ValidationError:
        return redirect('index')

    subscriber, created = Subscriber.objects.get_or_create(email=email)

    if request.user.is_authenticated and subscriber.user is None:
        subscriber.user = request.user
        subscriber.save()

    send_mail(
        subject=f'Ваша скидка {subscriber.discount}% в Sprylo',
        message=f'Спасибо за подписку! Вы получили скидку {subscriber.discount}% на заказ. '
                f'Она уже применена в вашей корзине.',
        from_email=None,
        recipient_list=[email],
    )

    return redirect('cart')


def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    item, created = CartItem.objects.get_or_create(product_link=product)
    if not created:
        item.amount += 1
        item.save()
    return redirect('cart')


def remove_from_cart(request, pk):
    item = get_object_or_404(CartItem, pk=pk)
    item.delete()
    return redirect('cart')


def increase_amount(request, pk):
    item = get_object_or_404(CartItem, pk=pk)
    item.amount += 1
    item.save()
    return redirect('cart')


def decrease_amount(request, pk):
    item = get_object_or_404(CartItem, pk=pk)
    if item.amount > 1:
        item.amount -= 1
        item.save()
    else:
        item.delete()
    return redirect('cart')
