from django.db import models

class CRV(models.Model):
    receipt_info = models.ForeignKey('Receipt', on_delete=models.CASCADE)
    category = models.CharField(max_length=100)
    unit_cost = models.DecimalField(max_digits=20, decimal_places=2)
    nature = models.CharField(max_length=100)
    gl_account = models.CharField(max_length=100)
    reason_of_receiving = models.TextField()
    payment_mode = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
class CRVItem(models.Model):
    crv = models.ForeignKey('CRV', on_delete=models.CASCADE, related_name='items')
    gl_account = models.CharField(max_length=100)
    nature = models.CharField(max_length=100)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    total_amount = models.DecimalField(max_digits=20, decimal_places=2)
    reason_of_receiving = models.TextField()
    item_type = models.CharField(max_length=50)
    receipt_number = models.CharField(max_length=50)  # or ForeignKey to Receipt if needed

