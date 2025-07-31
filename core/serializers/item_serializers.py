from decimal import ROUND_HALF_UP, Decimal
from rest_framework import serializers
from core.models import ItemNature, Item
from core.models.receipt import Receipt
from core.serializers.CRVserializer import ReceiptBaseInfoSerializer

class ItemNatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemNature
        fields = ['id', 'name']



class ItemSerializer(serializers.ModelSerializer):
    tax_amount = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    total_amount_after_tax = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    receipt_number = serializers.CharField()

    class Meta:
        model = Item
        fields = [
            'gl_account',
            'nature',
            'hs_code',
            'item_code',
            'item_type',
            'item_description',
            'unit_of_measurement',
            'unit_cost',
            'quantity',
            'raw_total_amount_before_tax',
            'tax_amount',
            'total_amount_after_tax',
            'receipt_number',
        ]

    def validate(self, data):
        receipt_number = data.get('receipt_number')

        try:
            receipt = Receipt.objects.select_related('receipt_name').get(receipt_number=receipt_number)
            receipt_name = receipt.receipt_name.name.lower().strip()
        except Receipt.DoesNotExist:
            receipt_name = None

        unit_cost = Decimal(data['unit_cost'])
        quantity = Decimal(data.get('quantity', 0))
        raw_total = unit_cost * quantity

        tax_rate = Decimal('0.0')

        if receipt_name == 'vat':
            tax_rate = Decimal('0.15')
        elif receipt_name == 'tot':
            item_type = data.get('item_type', '').lower()
            if item_type == 'service':
                tax_rate = Decimal('0.10')
            elif item_type == 'goods':
                tax_rate = Decimal('0.02')

        tax_amount = (raw_total * tax_rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        total_after_tax = (raw_total + tax_amount).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        data['raw_total_amount_before_tax'] = raw_total
        data['tax_amount'] = tax_amount
        data['total_amount_after_tax'] = total_after_tax

        # keep receipt_number as string (no model link)
        return data

