from rest_framework import serializers
from core.models import UserAccount
from core.models.buyer import Buyer

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = UserAccount
        fields = ['id', 'username', 'password']

    def create(self, validated_data):
        return UserAccount.objects.create_user(**validated_data)

class UserAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserAccount
        fields = ['id', 'username', 'is_active', 'created_at', 'updated_at']
class BuyerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Buyer
        fields=['id','tin_number','name','address']

