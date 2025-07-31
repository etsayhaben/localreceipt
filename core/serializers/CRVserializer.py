from rest_framework import serializers
from core.models.CRV import CRV
from core.models.buyer import Buyer
from core.models.company import CompanyProfile
from core.models.payment import PaymentMethod
from core.models.receipt import ReceiptBaseInfo
from core.serializers.receipt_serializers import ReceiptSerializer  # or your correct import path
class ReceiptBaseInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReceiptBaseInfo
        fields = [
            'id',
            'tin_number',
            'buyer',
            'receipt_number',
            'receipt_date',
            'receipt_catagory',
            'receipt_kind',
            'receipt_type',
            'receipt_name',
            'payment_method',
            'subtotal',
            'tax',
            'withholding_applicable',
            'total',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']



class CRVserializer(serializers.ModelSerializer):
       
    class Meta:
        model = CRV
        fields = [
            'id',
            'receipt_info',           # nested serializer
            'category',
            'unit_cost',
            'nature',
            'gl_account',
            'reason_of_receiving',
            'payment_mode',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        receipt_info_data = validated_data.pop('receipt_info')
        receipt_info_instance = ReceiptBaseInfo.objects.create(**receipt_info_data)
        crv_instance = CRV.objects.create(receipt_info=receipt_info_instance, **validated_data)
        return crv_instance

class CRVItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CRV
        fields = [
            'gl_account',
            'nature',
            'quantity',
            'amount',
            'total_amount',
            'reason_of_receiving',
            'item_type',
        ]

