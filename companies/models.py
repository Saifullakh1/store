from django.db import models


class Company(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")

    def __str__(self):
        return self.title


    class Meta:
        verbose_name = "Компания"
        verbose_name_plural = "Компании"
