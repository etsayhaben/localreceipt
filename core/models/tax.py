from django.db import models

class TaxCategory(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class TaxRate(models.Model):
    tax_category = models.ForeignKey(TaxCategory, related_name='rates', on_delete=models.CASCADE)
    applicable_to = models.CharField(max_length=50, blank=True)
    rate = models.DecimalField(max_digits=5, decimal_places=4)
    active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('tax_category', 'applicable_to')

    def __str__(self):
        label = self.applicable_to or 'general'
        return f"{self.tax_category.name} - {label}: {self.rate * 100}%"
