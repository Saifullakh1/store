from django.db import models
from django.contrib.auth.models import User
from products.models import Product
from django.utils import timezone



class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="cart_items", null=True, verbose_name="Пользователь")
    product_link = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="Продукт")
    amount = models.IntegerField(verbose_name="Количество", default=1)
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.product_link.title
    
    class Meta:
        verbose_name = 'Предмет в корзине'
        verbose_name_plural = 'Предметы в корзине'


class Subscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name="Email")
    discount = models.IntegerField(default=20, verbose_name="Скидка %")
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Подписчик'
        verbose_name_plural = 'Подписчики'
     
     