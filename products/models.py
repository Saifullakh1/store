from django.db import models
from categories.models import Category
from django.conf import settings


class CurrencyChoice(models.TextChoices):
    som = 'Som'
    dollar = 'Dollar'
    euro = 'Euro'


class Company(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название компании")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Компания'
        verbose_name_plural = 'Компании'


class Product(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    image = models.FileField(upload_to="products", verbose_name="Фото")
    price = models.IntegerField(default=0, verbose_name="Цена")
    currency = models.CharField(max_length=25, choices=CurrencyChoice.choices, default=CurrencyChoice.som, verbose_name="Валюта")
    count = models.IntegerField(default=0, verbose_name="Количество")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, related_name="product_category", null=True)
    company = models.ForeignKey(Company, on_delete=models.SET_NULL, related_name="product_company", null=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, related_name="product_user", null=True)


    def __str__(self):
        return self.title


    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'