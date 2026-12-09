from django.conf import settings
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.shortcuts import redirect

from .models import Subscriber


def subscribe(request):
    if request.method != 'POST':
        return redirect('index')

    email = request.POST.get('email', '').strip().lower()
    try:
        validate_email(email)
    except ValidationError:
        return redirect('index')

    Subscriber.objects.get_or_create(email=email)

    send_mail(
        'Ваша скидка 20% в Sprylo',
        'Спасибо за подписку! Скидка 20% уже добавлена в вашу корзину.',
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=True,
    )

    request.session['discount'] = 20
    request.session['subscribed_email'] = email
    return redirect('cart')
