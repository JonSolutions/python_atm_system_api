from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from atm_system_api.views import SendMoneyViewSet, CustomerViewSet, DepositViewSet, WithdrawViewSet, \
    MyTokenObtainPairView, AccountViewset

router = DefaultRouter()
router.register(r'customers', CustomerViewSet)
router.register(r'withdrawals', WithdrawViewSet)
router.register(r'deposits', DepositViewSet)
router.register(r'sends', SendMoneyViewSet)

router.register(r'accounts', AccountViewset)
urlpatterns = [
    path('api/', include(router.urls)),
    path('api/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
"""
customersBaseUrl = 'http://127.0.0.1:8000/atm/api/customers/'
withdrawalsBaseUrl = 'http://127.0.0.1:8000/atm/api/withdrawals/'
depositsBaseUrl = 'http://127.0.0.1:8000/atm/api/deposits/'
sendsBaseUrl = 'http://127.0.0.1:8000/atm/api/sends/'
accountsBaseUrl = 'http://127.0.0.1:8000/atm/api/accounts/'
"""