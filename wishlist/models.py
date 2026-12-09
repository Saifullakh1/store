from django.db import models
from products.models import Product
from django.utils import timezone



class FavoriteItem(models.Model):
    product_link = models.ForeignKey(Product, on_delete=models.CASCADE, unique=True, related_name="ИзбранныйПродукт")
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.product_link.title
    
    class Meta:
        verbose_name = 'Избранный предмет'
        verbose_name_plural = 'Избранные преметы'
        # Я думаю между Избранный предметы и Любимые предметы