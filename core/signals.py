from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.apps import apps
from .models import ReceiptKind, ReceiptName, PaymentMethodType, TaxRate,TaxCategory
from django.db.models.signals import post_save
from core.models import ReceiptKind
from core.models import ReceiptName, PaymentMethodType, TaxCategory
# @receiver(post_migrate)
# def create_initial_data(sender, **kwargs):
#     if sender.name == 'core':  # replace with your actual app name
#         # Receipt Kinds
#         for name in ["Manual", "Digital", "Electronic","Other"]:
#             ReceiptKind.objects.get_or_create(name=name)

#         # Receipt Types
#         for name in ["VAT", "TOT", "EXEMPTED"]:
#             ReceiptName.objects.get_or_create(name=name)

#         # Payment Methods
#         for method in ["Cash", "Bank"]:
#             PaymentMethodType.objects.get_or_create(method=method)

#         for name in ["VAT", "TOT", "EXEMPTED"]:
#             TaxCategory.objects.get_or_create(name=name)
# @receiver(post_save, sender=TaxCategory)
# def create_default_tax_rates(sender, instance, created, **kwargs):
#     """
#     Automatically create default TaxRate entries when a new TaxCategory is created.
#     For example:
#     - VAT → services: 15%, goods: 10%
#     - TOT → general: 2%
#     - Mixed → services: 15%, goods: 10%
#     """
#     if created:
#         if instance.name.lower() == 'vat':
#             TaxRate.objects.create(tax_category=instance, name='services', rate=0.15)
#         elif instance.name.lower() == 'tot':
#             TaxRate.objects.create(tax_category=instance, name='good', rate=0.02)
#             TaxRate.objects.create(tax_category=instance, name='service', rate=0.1)  # general rate
# # general rate
#         elif instance.name.lower() == 'mixed':
#             TaxRate.objects.create(tax_category=instance, name='services', rate=0.15)
#             TaxRate.objects.create(tax_category=instance, name='goods', rate=0.10)
#         elif instance.name.lower() == 'exempted':
#             # You can decide whether to skip or insert a 0% rate
#             TaxRate.objects.create(tax_category=instance, name='general', rate=0.00)
