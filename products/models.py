from django.db import models
from categories.models import Category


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


    def __str__(self):
        return self.title


    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'


class Banner(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    subtitle = models.CharField(max_length=255, blank=True, verbose_name="Подзаголовок")
    image = models.FileField(upload_to="banners", verbose_name="Картинка")
    link = models.CharField(max_length=255, blank=True, verbose_name="Ссылка")
    order = models.IntegerField(default=0, verbose_name="Порядок")

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['order']
        verbose_name = 'Баннер'
        verbose_name_plural = 'Баннеры'
