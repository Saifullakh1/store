from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.shortcuts import render, get_object_or_404, redirect
from .models import CartItem
from products.models import Product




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

def cart(request):
    items = CartItem.objects.all()
    total = 0
    for item in items:
        total += item.product_link.price * item.amount

    email = ""
    error = False
    discount = 0

    if request.method == "POST":
        email = request.POST.get("email", "")
        if "@" in email and "." in email:
            discount = total * 20 // 100
        else:
            error = True

    final_total = total - discount

    context = {
     "cartItems": items,"total": total,"email": email,"email_error": error,"discount": discount,"final_total": final_total,
    }
    return render(request, "cart.html", context)
