
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Product


def index(request):
    products = Product.objects.all()
    favourite_ids = request.session.get('favourites', [])

    return render(request, 'index.html', {
        'products': products,
        'favourite_ids': favourite_ids
    })


def pr_deta(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(request, 'pr_deta.html', {
        'product': product
    })


def favourites(request):
    favourite_ids = request.session.get('favourites', [])
    products = Product.objects.filter(id__in=favourite_ids)

    return render(request, 'favourites.html', {
        'products': products
    })


@require_POST
def toggle_favourite(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    favourite_ids = request.session.get('favourites', [])

    if product.id in favourite_ids:
        favourite_ids.remove(product.id)
    else:
        favourite_ids.append(product.id)

    request.session['favourites'] = favourite_ids

    return redirect('index')
