from rest_framework import serializers
from core.models import TaxCategory, TaxRate

# No need to import TaxCategorySerializer again

class TaxCategorySerializer(serializers.ModelSerializer):
    class Meta:
         model = TaxCategory
         fields = ['name', 'description']


class CreateTaxRateSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxRate
        fields = ['tax_category', 'applicable_to', 'rate']

    def create(self, validated_data):
        return TaxRate.objects.create(**validated_data)


class TaxRateSerializer(serializers.ModelSerializer):
    tax_category = TaxCategorySerializer(read_only=True)
    tax_category_id = serializers.PrimaryKeyRelatedField(
        queryset=TaxCategory.objects.all(),
        source='tax_category',
        write_only=True
    )

    class Meta:
        model = TaxRate
        fields = ['id', 'tax_category', 'tax_category_id', 'applicable_to', 'rate']
