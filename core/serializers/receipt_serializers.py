from django.forms import ValidationError
from rest_framework import serializers
from core.models import Receipt, PaymentMethod, PaymentMethodType
from core.models.buyer import Buyer
from core.models.company import CompanyProfile
from core.models.receipt import  ReceiptCatagory, ReceiptDocument, ReceiptKind, ReceiptName, ReceiptType
from core.serializers.company_serializers import BuyerSerializer
from .reference_serializers import PaymentMethodTypeSerializer, ReceiptKindSerializer, ReceiptNameSerializer, ReciptCatagorySerializer

class ReceiptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Receipt
        fields = '__all__'


         
         
class PaymentMethodSerializer(serializers.ModelSerializer):
    payment_method = serializers.PrimaryKeyRelatedField(
        queryset=PaymentMethodType.objects.all()
    )

    class Meta:
        model = PaymentMethod
        fields = ['id', 'payment_method', 'bank_name']



        
class ReceiptTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReceiptType
        fields = ['id', 'name']
        


        
class ReceiptSerializer(serializers.ModelSerializer):
    buyer = BuyerSerializer()

    payment_method = serializers.PrimaryKeyRelatedField(
        queryset=PaymentMethodType.objects.all(),
        write_only=True,
        required=False,
    )
    bank_name = serializers.CharField(max_length=100, required=False)

    tin_number = serializers.PrimaryKeyRelatedField(
        queryset=CompanyProfile.objects.all(),
    )

    class Meta:
        model = Receipt
        fields = [
            'id',
            'receipt_number',
            'calendar_type',
            'receipt_date',
            'receipt_catagory',
            'receipt_kind',
            'receipt_type',
            'receipt_name',
            'subtotal',
            'tax',
            'total',
            'withholding_applicable',
            'tin_number',
            'buyer',
            'payment_method',  # flat field for payment_method id
            'bank_name',       # flat field for bank name
        ]

    def create(self, validated_data):
        buyer_data = validated_data.pop('buyer')

        payment_method = validated_data.pop('payment_method', None)
        bank_name = validated_data.pop('bank_name', '')

        # Use or create buyer by unique tin_number
        tin_number = buyer_data.get('tin_number')
        try:
            buyer = Buyer.objects.get(tin_number=tin_number)
        except Buyer.DoesNotExist:
            buyer = Buyer.objects.create(**buyer_data)

        # Create receipt with buyer attached
        receipt = Receipt.objects.create(buyer=buyer, **validated_data)

        # If you want to create a PaymentMethod linked to receipt, do it here
        if payment_method is not None:
            PaymentMethod.objects.create(
                receipt=receipt,
                payment_method=payment_method,
                bank_name=bank_name
            )

        return receipt



class UploadReceiptSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReceiptDocument
        fields = ['receipt_number', 'seller_tin_number', 'buyer_tin_number', 'MainReceipt', 'attachment']

    def create(self, validated_data):
        receipt_number = validated_data.get('receipt_number')

        # Check for existing receipt with the same number
        if ReceiptDocument.objects.filter(receipt_number=receipt_number).exists():
            raise ValidationError({"receipt_number": "A receipt with this number already exists."})

        return ReceiptDocument.objects.create(**validated_data)