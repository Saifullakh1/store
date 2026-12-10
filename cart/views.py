from django.shortcuts import render, get_object_or_404, redirect
from django.core.mail import send_mail
from django.contrib import messages
from django.template.loader import render_to_string
from django.urls import reverse
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from .models import CartItem, Subscriber
from products.models import Product
from django.contrib.auth.decorators import login_required



@login_required
def cart(request):
    cart_items = CartItem.objects.filter(user=request.user)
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

    back = reverse('index') + '#newsletter'

    email = request.POST.get('email', '').strip().lower()
    try:
        validate_email(email)
    except ValidationError:
        messages.error(request, 'Please enter a valid email address.')
        return redirect(back)

    if Subscriber.objects.filter(email=email).exists():
        messages.info(request, 'You are already subscribed — your discount is waiting in the cart.')
        return redirect(back)

    subscriber = Subscriber.objects.create(email=email)

    try:
        send_mail(
            subject=f'Ваша скидка {subscriber.discount}% в Sprylo',
            message=f'Спасибо за подписку! Вы получили скидку {subscriber.discount}% на заказ. '
                    f'Она уже применена в вашей корзине.',
            from_email=None,
            recipient_list=[email],
            html_message=render_to_string('emails/subscribe.html', {'discount': subscriber.discount}),
        )
    except Exception:
        subscriber.delete()
        messages.error(request, "We couldn't send the email right now. Please try again later.")
        return redirect(back)

    messages.success(request, f'Done! Check your inbox — your {subscriber.discount}% discount is on its way.')
    return redirect(back)


@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    item, created = CartItem.objects.get_or_create(user=request.user, product_link=product)
    if not created:
        item.amount += 1
        item.save()
    return redirect('cart')


@login_required
def remove_from_cart(request, pk):
    item = get_object_or_404(CartItem, pk=pk, user=request.user)
    item.delete()
    return redirect('cart')


@login_required
def increase_amount(request, pk):
    item = get_object_or_404(CartItem, pk=pk, user=request.user)
    item.amount += 1
    item.save()
    return redirect('cart')


@login_required
def decrease_amount(request, pk):
    item = get_object_or_404(CartItem, pk=pk, user=request.user)
    if item.amount > 1:
        item.amount -= 1
        item.save()
    else:
        item.delete()
    return redirect('cart')
