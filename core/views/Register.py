from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from core.models.CRV import CRV
from core import models
from core.models import (
     Buyer, CompanyProfile, Item,
    Receipt, ReceiptKind, ReceiptName
)
from rest_framework.parsers import MultiPartParser, FormParser


from core.models.look_up_tables import PaymentMethodType
from core.models.payment import Bank
from core.models.receipt import ReceiptCatagory, ReceiptDocument, ReceiptType
from core.serializers.CRVserializer import CRVItemSerializer, CRVserializer
from core.serializers.BankSerializer import BankSerializer
from core.serializers.user_serializers import UserRegisterSerializer
from core.serializers.company_serializers import BuyerSerializer, CompanyProfileSerializer
from core.serializers.item_serializers import ItemSerializer
from core.serializers.receipt_serializers import  ReceiptSerializer, ReceiptTypeSerializer, UploadReceiptSerializer
from core.serializers.reference_serializers import PaymentMethodTypeSerializer, ReceiptKindSerializer, ReceiptNameSerializer, ReciptCatagorySerializer


# ----------------------------
# 🔐 Register User
# ----------------------------
class RegisterUserView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer
    permission_classes = [AllowAny]


# ----------------------------
# 👤 Create Buyer
# ----------------------------


# ----------------------------
# 🏢 Create/Update Company Profile
# ----------------------------
class CompanyProfileCreateOrUpdateView(generics.CreateAPIView):
    serializer_class = CompanyProfileSerializer
    permission_classes = [IsAuthenticated]

    
    
class ReceiptCategoryCreateView(generics.CreateAPIView):
    serializer_class = ReciptCatagorySerializer
    permission_classes = [IsAuthenticated]

# ----------------------------
# 📦 Create Item
# ----------------------------
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

class ItemCreateView(generics.CreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Item.objects.all()  # Required for generic views

    def get_serializer_class(self):
        receipt_catagory = self.request.data[0].get("receipt_catagory") if isinstance(self.request.data, list) else None
        if receipt_catagory == "CRV":
            return CRVItemSerializer
        return ItemSerializer

    def create(self, request, *args, **kwargs):
        items_data = request.data

        if not isinstance(items_data, list):
            return Response({"detail": "Expected a list of items."}, status=status.HTTP_400_BAD_REQUEST)

        serializer_class = self.get_serializer_class()
        serializer = serializer_class(data=items_data, many=True)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        return Response(serializer.data, status=status.HTTP_201_CREATED)

# ----------------------------
# 🧾 Create Receipt
# ----------------------------
class ReceiptCreateAPIView(generics.CreateAPIView):
    queryset = Receipt.objects.all()
    serializer_class = ReceiptSerializer
    permission_classes = [IsAuthenticated]
    
class pyamentMethodCreateView(generics.CreateAPIView):
    queryset = PaymentMethodType.objects.all()
    serializer_class = PaymentMethodTypeSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            payment_method_type = serializer.save()
            return Response({
                "message": "Payment method type created successfully",
                "payment_method_type": PaymentMethodTypeSerializer(payment_method_type).data
            }, status=201)
        return Response(serializer.errors, status=400)





# ----------------------------
# 🧾 Create Receipt Kind
# ----------------------------
class ReceiptKindCreateView(generics.CreateAPIView):
    queryset = ReceiptKind.objects.all()
    serializer_class = ReceiptKindSerializer
    permission_classes = [IsAuthenticated]


# ----------------------------
# 🧾 Create Receipt Name
# ----------------------------
class ReceiptNameCreateView(generics.CreateAPIView):
    queryset = ReceiptName.objects.all()
    serializer_class = ReceiptNameSerializer
    permission_classes = [IsAuthenticated]
    
class ReceiptTypeCreateView(generics.CreateAPIView):
    queryset = ReceiptType.objects.all()
    serializer_class = ReceiptTypeSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            receipt_type = serializer.save()
            return Response({
                "message": "Receipt type created successfully",
                "receipt_type": ReceiptTypeSerializer(receipt_type).data
            }, status=201)
        return Response(serializer.errors, status=400)
class CreateBuyerView(generics.CreateAPIView):
    queryset = Buyer.objects.all()
    serializer_class = BuyerSerializer
    permission_classes = [IsAuthenticated]
    
    
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            Buyer = serializer.save()
            return Response({
                "message": "Buyer created successfully",
                "receipt_type": BuyerSerializer(Buyer).data
            }, status=201)
        return Response(serializer.errors, status=400)
    
class Create_Banks_View(generics.CreateAPIView):
    queryset=Bank.objects.all()
    serializer_class=BankSerializer
    permission_classes=[IsAuthenticated]
     
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            Bank = serializer.save()
            return Response({
                "message": "Bank created successfully",
                "receipt_type": BankSerializer(Bank).data
            }, status=201)
        return Response(serializer.errors, status=400)
class UploadReceiptDocumentView(generics.CreateAPIView):
    queryset = ReceiptDocument.objects.all()
    serializer_class = UploadReceiptSerializer
    parser_classes = [MultiPartParser, FormParser]
    permission_classes = [IsAuthenticated]
    
    
class CashReceiptVoucherCreateView(generics.CreateAPIView):
    queryset = CRV.objects.all()
    serializer_class = CRVserializer
    permission_classes = [IsAuthenticated]



