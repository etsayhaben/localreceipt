from core import serializers
from core.models.payment import Bank


class BankSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bank
        fields = ['id', 'bank_name']
        read_only_fields = ['id']

    def validate_bank_name(self, value):
        if not value:
            raise serializers.ValidationError("Bank name cannot be empty.")
        return value.strip()  # Ensure no leading/trailing spaces