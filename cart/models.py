from django.db import models
from products.models import Product
from django.utils import timezone



class CartItem(models.Model):
    product_link = models.ForeignKey(Product, on_delete=models.CASCADE, unique=True, related_name="Продукт")
    amount = models.IntegerField(verbose_name="Количество", default=1)
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.product_link.title
    
    class Meta:
        verbose_name = 'Предмет в корзине'
        verbose_name_plural = 'Предметы в корзине'
     
     