from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate


def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 != password2:
            messages.error(request, 'Not correct password')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'This username is taken')
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            auth_login(request, user)
            return redirect('index')
    return render(request, 'users/register.html')


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            next_url = request.GET.get('next', '')
            if next_url.startswith('/'):
                return redirect(next_url)
            return redirect('index')

    return render(request, 'users/login.html')


def logout(request):
    auth_logout(request)
    return redirect('index')
