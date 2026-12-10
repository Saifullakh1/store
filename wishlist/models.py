from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone

from products.models import Product


class FavoriteItem(models.Model):
    created_at = models.DateTimeField(default=timezone.now)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    product_link = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="ИзбранныйПродукт")

    def __str__(self):
        return self.product_link.title

    class Meta:
        verbose_name = "Избранный предмет"
        verbose_name_plural = "Избранные преметы"
        unique_together = ('user', 'product_link')
