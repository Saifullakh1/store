from django.db import models
from django.contrib.auth.models import User
from products.models import Product
from django.utils import timezone



class FavoriteItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favorite_items", null=True, verbose_name="Пользователь")
    product_link = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="ИзбранныйПродукт")
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.product_link.title
    
    class Meta:
        verbose_name = 'Избранный предмет'
        verbose_name_plural = 'Избранные преметы'
        # Я думаю между Избранный предметы и Любимые предметы