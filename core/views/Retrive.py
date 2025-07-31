from rest_framework import generics, filters
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.permissions import AllowAny, IsAuthenticated
from core.models import (
    Buyer, ReceiptKind, ReceiptName, CompanyProfile,
    PaymentMethodType, TaxCategory, TaxRate,
    Receipt, ItemNature, Item,
    PaymentMethod, WithholdingDocument
)

from core.models.CRV import CRV
from core.models.payment import Bank
from core.models.receipt import ReceiptCatagory, ReceiptType
from core.serializers.BankSerializer import BankSerializer
from core.serializers.CRVserializer import CRVserializer
from core.serializers.auth_serializers import MyTokenObtainPairSerializer
from core.serializers.company_serializers import BuyerSerializer, CompanyProfileSerializer
from core.serializers.item_serializers import ItemNatureSerializer, ItemSerializer
from core.serializers.receipt_serializers import PaymentMethodSerializer, ReceiptSerializer, ReceiptTypeSerializer
from core.serializers.reference_serializers import (
    ReceiptKindSerializer, ReceiptNameSerializer,
    PaymentMethodTypeSerializer, ReciptCatagorySerializer,
)
from core.serializers.tax_related_serializers import CreateTaxRateSerializer, TaxCategorySerializer, TaxRateSerializer
from core.serializers.user_serializers import UserRegisterSerializer


# Auth/Login View
class LoginView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer


# Register User (optional read-only registration listing if needed)
class RegisterUserView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer
    permission_classes = [AllowAny]

class ReceiptCatagoryListAPIView(generics.ListAPIView):
    queryset = ReceiptCatagory.objects.all()
    serializer_class = ReciptCatagorySerializer
    permission_classes = [IsAuthenticated]


# List Views for GET-only endpoints

class BuyerListView(generics.ListAPIView):
    queryset = Buyer.objects.all()
    serializer_class = BuyerSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'tin']
    ordering_fields = ['name', 'tin', 'id']

class ReceiptKindListAPIView(generics.ListAPIView):
    queryset = ReceiptKind.objects.all()
    serializer_class = ReceiptKindSerializer
    permission_classes = [IsAuthenticated]


class ReceiptNameListAPIView(generics.ListAPIView):
    queryset = ReceiptName.objects.all()
    serializer_class = ReceiptNameSerializer
    permission_classes = [IsAuthenticated]


class CompanyProfileListAPIView(generics.ListAPIView):
    queryset = CompanyProfile.objects.all()
    serializer_class = CompanyProfileSerializer
    permission_classes = [IsAuthenticated]


class PaymentMethodTypeListAPIView(generics.ListAPIView):
    queryset = PaymentMethodType.objects.all()
    serializer_class = PaymentMethodTypeSerializer
    permission_classes = [IsAuthenticated]


class taxCategoryListAPIView(generics.ListAPIView):
    queryset = TaxCategory.objects.all()
    serializer_class = TaxCategorySerializer
    permission_classes = [IsAuthenticated]

class TaxRateListAPIView(generics.ListAPIView):
    queryset = TaxRate.objects.all()
    serializer_class = TaxRateSerializer
    permission_classes = [IsAuthenticated]

class ReceiptHeaderListAPIView(generics.ListAPIView):
    queryset = Receipt.objects.all()
    serializer_class = ReceiptSerializer

class ItemNatureListAPIView(generics.ListAPIView):
    queryset = ItemNature.objects.all()
    serializer_class = ItemNatureSerializer
    permission_classes = [IsAuthenticated]

class ItemListAPIView(generics.ListAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [IsAuthenticated]

class PaymentMethodListAPIView(generics.ListAPIView):
    queryset = PaymentMethod.objects.all()
    serializer_class = PaymentMethodSerializer
    permission_classes = [IsAuthenticated]

# class WithholdingDocumentListAPIView(generics.ListAPIView):
#     queryset = WithholdingDocument.objects.all()
#     serializer_class = WithholdingDocumentSerializer
    
class ReceiptTypeListView(generics.ListAPIView):
    queryset = ReceiptType.objects.all()
    serializer_class = ReceiptTypeSerializer
    permission_classes = [IsAuthenticated]
class getBankNameView(generics.ListAPIView):
    queryset = Bank.objects.all()
    serializer_class = BankSerializer
    permission_classes = [IsAuthenticated]
    
class ListUserCompaniesView(generics.ListAPIView):
    serializer_class = CompanyProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CompanyProfile.objects.filter(created_by=self.request.user)
class CashReceiptVoucherDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CRV.objects.all()
    serializer_class = CRVserializer
