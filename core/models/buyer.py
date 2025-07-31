from django.db import models
from django.core.validators import RegexValidator

class Buyer(models.Model):
    tin_number = models.CharField(max_length=10, unique=True,
        validators=[RegexValidator(regex=r'^\d{10}$', message='TIN must be exactly 10 digits.')])
    name = models.CharField(max_length=255)
    address = models.TextField()

    class Meta:
        verbose_name_plural = "Buyers"

    def __str__(self):
        return self.name
