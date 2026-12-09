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
    tovari = CartItem.objects.all()
    summa = 0
    for x in tovari:
        summa = summa + x.product_link.price * x.amount
    milo = ""
    osh = False
    if request.method == "POST":
        milo = request.POST.get("email", "").strip()
        try:
            validate_email(milo)
        except ValidationError:
            osh = True
    skidka = 0
    if milo != "" and osh == False:
        skidka = summa * 20 / 100
    itog = summa - skidka
    dannie = {
    "cartItems": tovari,"total": summa,"email": milo,"email_error": osh,"discount": skidka,"final_total": itog,
    }
    return render(request, "cart.html", dannie)
