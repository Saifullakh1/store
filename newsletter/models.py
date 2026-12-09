from django.db import models

# Create your models here.

class Subscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name='Почта')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата подписки')

    def __str__(self):
        return self.email