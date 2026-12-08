from django.shortcuts import render, get_object_or_404, redirect
from .models import FavoriteItem
from products.models import Product


def wishlist(request):
    favorite_items = FavoriteItem.objects.all()
    return render(request, 'wishlist.html', {'favoriteItems': favorite_items})


def add_to_wishlist(request, pk):
    product = get_object_or_404(Product, pk=pk)
    FavoriteItem.objects.get_or_create(product_link=product)
    return redirect('wishlist')


def remove_from_wishlist(request, pk):
    item = get_object_or_404(FavoriteItem, pk=pk)
    item.delete()
    return redirect('wishlist')