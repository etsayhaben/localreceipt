from django.db import models


from .look_up_tables import PaymentMethodType
from .buyer import Buyer
from .user import UserAccount


class PaymentMethod(models.Model):
    receipt = models.ForeignKey('core.Receipt', on_delete=models.CASCADE, related_name='payment_methods', null=True, blank=True)
    payment_method = models.ForeignKey(PaymentMethodType, on_delete=models.CASCADE, related_name='payment_methods')
    bank_name = models.CharField(max_length=100, blank=True)


class Bank(models.Model):
    bank_name=models.CharField(max_length=50,blank=True,null=True)
    
    def __str__(self):
        return self.bank_name
    
class WithholdingDocument(models.Model):
    
    withholding_receipt_no = models.CharField(max_length=50)
    withholding_receipt_date = models.DateField()
    buyer = models.ForeignKey(Buyer, on_delete=models.CASCADE, related_name='withholding_documents')
    seller_tin_number = models.ForeignKey(UserAccount, on_delete=models.CASCADE, related_name='withholding_documents')
    subtotal_amount = models.DecimalField(max_digits=20, decimal_places=2)
    amount_deducted = models.DecimalField(max_digits=20, decimal_places=2, default=0.00)

    def __str__(self):
        return f"Withholding #{self.withholding_receipt_no}"
