from django.db import models
from products.models import Product
from django.utils import timezone
from django.contrib.auth.models import User



class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    product_link = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="Продукт")
    amount = models.IntegerField(verbose_name="Количество", default=1)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.product_link.title

    class Meta:
        verbose_name = 'Предмет в корзине'
        verbose_name_plural = 'Предметы в корзине'
        unique_together = ('user', 'product_link')


class Subscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name="Email")
    discount = models.IntegerField(default=20, verbose_name="Скидка %")
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Подписчик'
        verbose_name_plural = 'Подписчики'

