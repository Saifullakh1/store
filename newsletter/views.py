from django.shortcuts import redirect
from django.core.mail import send_mail
from .models import Subscriber

# Create your views here.


def subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        subscriber, created = Subscriber.objects.get_or_create(email=email)

        if created:
            send_mail(
                'Спасибо!',
                'Ваш промокод на скидку 20%: WELCOME20',
                'abc123@sprylo.kg',
                [email],
            )

    return redirect('index')