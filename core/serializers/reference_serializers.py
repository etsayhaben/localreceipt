from rest_framework import serializers
from core.models import ReceiptKind, ReceiptName, PaymentMethodType
from core.models.receipt import ReceiptCatagory

class ReceiptKindSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReceiptKind
        fields = ['id', 'name']
        

class ReceiptNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReceiptName
        fields = ['id', 'name']

class PaymentMethodTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentMethodType
        fields = ['id', 'method']


class ReciptCatagorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ReceiptCatagory
        fields = ['id', 'name']