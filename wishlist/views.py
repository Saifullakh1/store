from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import FavoriteItem
from products.models import Product


@login_required
def wishlist(request):
    favorite_items = FavoriteItem.objects.filter(user=request.user)
    return render(request, 'wishlist.html', {'favoriteItems': favorite_items})


@login_required
def add_to_wishlist(request, pk):
    product = get_object_or_404(Product, pk=pk)
    FavoriteItem.objects.get_or_create(user=request.user, product_link=product)
    return redirect('wishlist')


@login_required
def remove_from_wishlist(request, pk):
    item = get_object_or_404(FavoriteItem, pk=pk, user=request.user)
    item.delete()
    return redirect('wishlist')