from django.db import models

# Create your models here.

class Company(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")

    def __str__(self):
        return self.title




    