from django.db import models

class PaymentMethodType(models.Model):
    method = models.CharField(max_length=30, unique=True)  #(Cash on Hand, Bank (Ck or Transfer), Wallet,
#Credit)

    def __str__(self):
        return self.method.capitalize()

    def save(self, *args, **kwargs):
        self.method = self.method.capitalize().strip()
        super().save(*args, **kwargs)


