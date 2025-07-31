from rest_framework import serializers
from core.models import CompanyProfile, Buyer
from django.contrib.auth import get_user_model

User = get_user_model()

class CompanyProfileSerializer(serializers.ModelSerializer):
    created_by_username = serializers.CharField(write_only=True)

    class Meta:
        model = CompanyProfile
        fields = [
            'tin_number', 'company_name',
            'company_email', 'company_address',
            'created_by_username'
        ]

    def create(self, validated_data):
        username = validated_data.pop('created_by_username')

        # ✅ Lookup user from username
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError({
                "created_by_username": "User with this username does not exist."
            })

        # ✅ Now create CompanyProfile using correct fields
        return CompanyProfile.objects.create(created_by=user, **validated_data)


class BuyerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Buyer
        fields = '__all__'
