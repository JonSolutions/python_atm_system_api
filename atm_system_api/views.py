from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from atm_system_api.models import Customer, Withdraw, Deposit, SendMoney, Account
from atm_system_api.serializers import CustomerSerializer, WithdrawSerializer, DepositSerializer, SendMoneySerializer, \
    MyTokenObtainPairSerializer, AccountSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import serializers


# Create your views here.
class CustomerViewSet(viewsets.ModelViewSet):
    serializer_class = CustomerSerializer
    queryset = Customer.objects.all()
    # permission_classes = [IsAuthenticatedOrReadOnly]

class WithdrawViewSet(viewsets.ModelViewSet):
    serializer_class = WithdrawSerializer
    queryset = Withdraw.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]


class DepositViewSet(viewsets.ModelViewSet):
    serializer_class = DepositSerializer
    queryset = Deposit.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]

class SendMoneyViewSet(viewsets.ModelViewSet):
    serializer_class = SendMoneySerializer
    queryset = SendMoney.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]

class AccountViewset(viewsets.ModelViewSet):
    serializer_class = AccountSerializer
    queryset = Account.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        account = Account.objects.get(customer_id=request.user.id)
        return Response({"account_id": account.id})


class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer