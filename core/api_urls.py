from django.urls import path

from core.views.Register import (
    
    CashReceiptVoucherCreateView,
    Create_Banks_View,
    CreateBuyerView,
    ReceiptCategoryCreateView,
    ReceiptTypeCreateView,
    
    RegisterUserView,
     CompanyProfileCreateOrUpdateView, ItemCreateView,
    ReceiptCreateAPIView,
    ReceiptKindCreateView, ReceiptNameCreateView,
    pyamentMethodCreateView,UploadReceiptDocumentView
)

from core.views.Retrive import (
    
    CashReceiptVoucherDetailView,
    ListUserCompaniesView,
    LoginView,  # ✅ Moved here
    BuyerListView, CompanyProfileListAPIView, ItemListAPIView,
    ItemNatureListAPIView, PaymentMethodListAPIView, PaymentMethodTypeListAPIView,
    ReceiptCatagoryListAPIView,
    ReceiptHeaderListAPIView, ReceiptKindListAPIView, ReceiptNameListAPIView,
    ReceiptTypeListView,
    TaxRateListAPIView,
    getBankNameView, taxCategoryListAPIView
)


urlpatterns = [
    # 🔐 Authentication
    path('auth/register', RegisterUserView.as_view(), name='user-register'),
    path('auth/login', LoginView.as_view(), name='login'),  # ✅ Fixed

    # 👤 Buyers
    path('buyers', BuyerListView.as_view(), name='buyer-list'),
    path('buyers/new', CreateBuyerView.as_view(), name='buyer-create'),

    # 🏢 Company Profiles
    path('company-profiles', CompanyProfileListAPIView.as_view(), name='company-profile-list'),
    path('company-profiles/new', CompanyProfileCreateOrUpdateView.as_view(), name='company-profile-create'),
    
    # 📦 Items & Natures
    path('items', ItemListAPIView.as_view(), name='item-list'),
    path('create-item', ItemCreateView.as_view(), name='item-create'),
    path('item-natures', ItemNatureListAPIView.as_view(), name='item-nature-list'),

    # 🧾 Receipts
    path('receipt-headers', ReceiptHeaderListAPIView.as_view(), name='receipt-header-list'),
    path('receipt-kinds', ReceiptKindListAPIView.as_view(), name='receipt-kind-list'),

    path('receipt-kinds/new', ReceiptKindCreateView.as_view(), name='receipt-kind-create'),  # ✅ POST
    path('receipt-names', ReceiptNameListAPIView.as_view(), name='receipt-name-list'),
    path('receipt-names/new', ReceiptNameCreateView.as_view(), name='receipt-name-create'),  # ✅ POST
    path('create-receipts', ReceiptCreateAPIView.as_view(), name='receipt-create'),
    path('receipt-categories', ReceiptCatagoryListAPIView.as_view(), name='receipt-category-list'),
    # 💳 Payment
    path('payment-method-types', PaymentMethodTypeListAPIView.as_view(), name='payment-method-type-list'),
    path('create-payment-method-types', pyamentMethodCreateView.as_view(), name='payment-method-type-list'),

    path('receipt-categories/new', ReceiptCategoryCreateView.as_view(), name='receipt-category-create'),  # ✅ POST
    path('create_receipt_types', ReceiptTypeCreateView.as_view(), name='receipt-type-list'),  # ✅ List all receipt types
    # 📑 Withholding
    path('receipt_types', ReceiptTypeListView.as_view(), name='receipt-type-create'),
    path('bank/new',Create_Banks_View.as_view(),name="create-banks"),
    path('bank-names',getBankNameView.as_view(),name="receive banks"),
    # 🧾 Tax
    path('tax-categories', taxCategoryListAPIView.as_view(), name='tax-category-list'),
    path('tax-rates', TaxRateListAPIView.as_view(), name='tax-rate-list'),
    path('upload-receipt-documents',UploadReceiptDocumentView.as_view(),name='upload-document'),
    path('my-companies', ListUserCompaniesView.as_view(), name='my-companies'),
    
    path('create-crv', ItemCreateView.as_view(), name='crv-list-create'),
    path('get-crv/<int:pk>/', CashReceiptVoucherDetailView.as_view(), name='crv-detail'),

 ]
