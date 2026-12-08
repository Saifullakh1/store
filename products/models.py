from django.db import models
from categories.models import Category


class CurrencyChoice(models.TextChoices):
    som = 'Som'
    dollar = 'Dollar'
    euro = 'Euro'


class Product(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    image = models.FileField(upload_to="products", verbose_name="Фото")
    price = models.IntegerField(default=0, verbose_name="Цена")
    currency = models.CharField(max_length=25, choices=CurrencyChoice.choices, default=CurrencyChoice.som, verbose_name="Валюта")
    count = models.IntegerField(default=0, verbose_name="Количество")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, related_name="product_category", null=True)


    def __str__(self):
        return self.title


    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'



class Favorite(models.Model):
    product = models.ForeignKey('Product', on_delete=models.CASCADE, related_name='favorites')

    def __str__(self):
        return f'Fav{self.product}'

class CartItem(models.Model):
    product = models.ForeignKey('Product', on_delete=models.CASCADE, related_name='cart_items')
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.product} x{self.quantity}'