from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login as auth_login, authenticate
from products.models import Product
from cart.models import CartItem, Subscriber
from wishlist.models import FavoriteItem


def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 == password2:
            try:
                user = User.objects.create_user(username=username, email=email)
                user.set_password(password1)
                user.save()
                login(request, user)
                return redirect('index')
            except:
                return messages.error(request, 'Not correct some value')
    else:
        messages.error(request, 'Not correct password')
    return render(request, 'users/register.html')


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('index')

    return render(request, 'users/login.html')


def profile(request):
    if request.user.is_authenticated: 
        username = request.user.username
        email = request.user.email
        orders = Product.objects.filter(user=request.user)
        carts = CartItem.objects.filter(user=request.user)
        subs = Subscriber.objects.filter(user=request.user)
        favorites = FavoriteItem.objects.filter(user=request.user)
    else:
        return redirect('login')
    
    return render(request, 'profile.html', {'username': username, 'email': email, 'orders': orders, 'subs': subs, 'carts': carts, 'favorites': favorites})