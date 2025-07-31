from django.db import models
from django.core.validators import RegexValidator

from django.conf import settings

class CompanyProfile(models.Model):
    tin_number = models.CharField(
        max_length=10,
        primary_key=True,
        validators=[RegexValidator(regex=r'^\d{10}$', message='TIN must be exactly 10 digits.')]
    )
    company_name = models.CharField(max_length=255)
    company_email = models.EmailField()
    company_address = models.TextField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='companies')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
