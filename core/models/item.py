from django.db import models
from .receipt import Receipt

class ItemNature(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Item(models.Model):
    CATEGORY_CHOICES = (('goods', 'Goods'), ('service', 'Service'))
    gl_account = models.CharField(max_length=10)
    nature = models.CharField(max_length=50,null=True, blank=True)
    hs_code = models.CharField(max_length=20)
    item_code = models.CharField(max_length=20)
    item_type = models.CharField(max_length=50, choices=CATEGORY_CHOICES, null=True, blank=True)
    item_description = models.TextField()
    unit_of_measurement = models.CharField(max_length=50,null=True, blank=True)
    unit_cost = models.DecimalField(max_digits=20, decimal_places=2)
    quantity = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    raw_total_amount_before_tax = models.DecimalField(max_digits=20, decimal_places=2)
    tax_amount=models.DecimalField(max_digits=20,decimal_places=2)
    total_amount_after_tax=models.DecimalField(max_digits=20,decimal_places=2)
    receipt_number = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.item_code}: {self.item_description}"
