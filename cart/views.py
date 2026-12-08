from django.shortcuts import render, get_object_or_404, redirect
from .models import CartItem
from products.models import Product


def cart(request):
    cart_items = CartItem.objects.all()
    total = sum(item.product_link.price * item.amount for item in cart_items)
    return render(request, 'cart.html', { 'cartItems': cart_items, 'total': total })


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
