from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from atm_system_api.models import Customer, Withdraw, Deposit, SendMoney
from atm_system_api.serializers import CustomerSerializer, WithdrawSerializer, DepositSerializer, SendMoneySerializer


# Create your views here.
class CustomerViewSet(viewsets.ModelViewSet):
    serializer_class = CustomerSerializer
    queryset = Customer.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]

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