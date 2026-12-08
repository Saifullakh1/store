from django.shortcuts import render, redirect
from products.models import Product

# Create your views here.

def cart_view(request):
    cart = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart)

    items = []
    total = 0
    for product in products:
        qty = cart.count(product.id)
        subtotal = product.price * qty
        total += subtotal
        items.append({'product': product, 'qty': qty, 'subtotal': subtotal})

    return render(request, 'cart.html', {'items': items, 'total': total, 'count': len(cart)})


def add_to_cart(request, id):
    cart = request.session.get('cart', [])
    cart.append(id)
    request.session['cart'] = cart
    return redirect('cart')


def remove_from_cart(request, id):
    cart = request.session.get('cart', [])
    while id in cart:
        cart.remove(id)
    request.session['cart'] = cart
    return redirect('cart')



def wishlist_view(request):
    wishlist = request.session.get('wishlist', [])
    products = Product.objects.filter(id__in=wishlist)
    return render(request, 'wishlist.html', {'products': products})


def add_to_wishlist(request, id):
    wishlist = request.session.get('wishlist', [])
    if id not in wishlist:
        wishlist.append(id)
    request.session['wishlist'] = wishlist
    return redirect('wishlist')


def remove_from_wishlist(request, id):
    wishlist = request.session.get('wishlist', [])
    if id in wishlist:
        wishlist.remove(id)
    request.session['wishlist'] = wishlist
    return redirect('wishlist')