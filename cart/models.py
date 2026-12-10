from django.db import models
from products.models import Product
from django.utils import timezone
from django.conf import settings



class CartItem(models.Model):
    product_link = models.ForeignKey(Product, on_delete=models.CASCADE, unique=True, related_name="Продукт")
    amount = models.IntegerField(verbose_name="Количество", default=1)
    created_at = models.DateTimeField(default=timezone.now)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, related_name="cartitem_user", null=True)

    
    def __str__(self):
        return self.product_link.title
    
    class Meta:
        verbose_name = 'Предмет в корзине'
        verbose_name_plural = 'Предметы в корзине'


class Subscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name="Email")
    discount = models.IntegerField(default=20, verbose_name="Скидка %")
    created_at = models.DateTimeField(default=timezone.now)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, related_name="subscriber_user", null=True)

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Подписчик'
        verbose_name_plural = 'Подписчики'
     
     