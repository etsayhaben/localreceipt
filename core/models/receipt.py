from django.db import models

from core.models.buyer import Buyer
from core.models.payment import PaymentMethod
from .company import CompanyProfile
class ReceiptName(models.Model):  #cash vat cash tot cash exmpted, credit vat credit tot, credit exempted 
    name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.name.upper()

    def save(self, *args, **kwargs):
        self.name = self.name.upper().strip()
        super().save(*args, **kwargs)
        
class ReceiptKind(models.Model):  #manual digital electronics and other
    name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.name.title()

    def save(self, *args, **kwargs):
        self.name = self.name.title().strip()
        super().save(*args, **kwargs)
class ReceiptCatagory(models.Model):  #income expense
    name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.name.title()

    def save(self, *args, **kwargs):
        self.name = self.name.title().strip()
        super().save(*args, **kwargs)
class ReceiptType(models.Model):
    name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.name.title()

    def save(self, *args, **kwargs):
        self.name = self.name.title().strip()
        super().save(*args, **kwargs)
        
    


from django.db import models

class Receipt(models.Model):
    # Company Info
    tin_number = models.ForeignKey(
        CompanyProfile,
        on_delete=models.CASCADE,
        related_name='receipt'
    )

    # Buyer Info (optional)
    buyer = models.ForeignKey(
        Buyer,
        on_delete=models.CASCADE,
        related_name='receipts',
        null=True,
        blank=True
    )

    # Receipt Info
    receipt_number = models.CharField(max_length=50, unique=True)
    calendar_type = models.CharField(max_length=10, null=True, blank=True)
    receipt_date = models.DateField()

    receipt_catagory = models.ForeignKey(
        ReceiptCatagory,
        on_delete=models.CASCADE,
        related_name="receipt_catagory",
        blank=True,
        null=True
    )

    receipt_kind = models.ForeignKey(
        ReceiptKind,
        on_delete=models.CASCADE,
        related_name='base_infos'
    )

    receipt_type = models.ForeignKey(
        ReceiptType,
        on_delete=models.CASCADE,
    )

    receipt_name = models.ForeignKey(
        ReceiptName,
        on_delete=models.CASCADE,
    )

    # Financial Info
    category = models.CharField(
        max_length=10,
        choices=[('income', 'Income'), ('expense', 'Expense')]
    )

    # ➕ Payment Method (New One-to-One ForeignKey)
    payment_method = models.ForeignKey(
        PaymentMethod,
        on_delete=models.CASCADE,
        related_name="receipts",blank=True, null=True
    )
    subtotal = models.DecimalField(max_digits=20, decimal_places=2)
    tax = models.DecimalField(max_digits=20, decimal_places=2)
    withholding_applicable = models.BooleanField()
    total = models.DecimalField(max_digits=20, decimal_places=2)

    

    def __str__(self):
        return f"{self.receipt_number} - {self.receipt_date}"

    from django.db import models

class ReceiptDocument(models.Model):
    receipt_number = models.CharField(max_length=100)  # For reference
    seller_tin_number = models.CharField(max_length=10)
    buyer_tin_number = models.CharField(max_length=10)
    MainReceipt = models.FileField(upload_to="receipts/", null=False)  # Required
    attachment = models.FileField(upload_to="attachments/", null=True, blank=True)  # Optional
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Document: {self.receipt_number}"
class ReceiptBaseInfo(models.Model):
    # Seller info: CompanyProfile usually has TIN, Name, Address
    tin_number = models.ForeignKey(
        CompanyProfile,
        on_delete=models.CASCADE,
        related_name='receipt_base_infos'
    )

    # Buyer info (optional)
    buyer = models.ForeignKey(
        Buyer,
        on_delete=models.CASCADE,
        related_name='receipt_base_infos',
        null=True,
        blank=True
    )

    receipt_number = models.CharField(max_length=50, unique=True)
    receipt_date = models.DateField()

    receipt_catagory = models.ForeignKey(
        ReceiptCatagory,
        on_delete=models.CASCADE,
        related_name='receipt_base_infos',
        null=True,
        blank=True
    )

    receipt_kind = models.ForeignKey(
        ReceiptKind,
        on_delete=models.CASCADE,
        related_name='receipt_base_infos'
    )

    receipt_type = models.ForeignKey(
        ReceiptType,
        on_delete=models.CASCADE,
        related_name='receipt_base_infos'
    )

    receipt_name = models.ForeignKey(
        ReceiptName,
        on_delete=models.CASCADE,
        related_name='receipt_base_infos'
    )

    payment_method = models.ForeignKey(
        PaymentMethod,
        on_delete=models.CASCADE,
        related_name='receipt_base_infos',
        null=True,
        blank=True
    )

    subtotal = models.DecimalField(max_digits=20, decimal_places=2)
    tax = models.DecimalField(max_digits=20, decimal_places=2)
    withholding_applicable = models.BooleanField(default=False)
    total = models.DecimalField(max_digits=20, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Receipt {self.receipt_number} - {self.receipt_date}"
