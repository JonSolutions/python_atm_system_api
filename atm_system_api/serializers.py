from rest_framework import serializers
from .models import Customer, Deposit, SendMoney, Withdraw


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'


class DepositSerializer(serializers.ModelSerializer):
    class Meta:
        model = Deposit
        fields = '__all__'

class SendMoneySerializer(serializers.ModelSerializer):
    class Meta:
        model = SendMoney
        fields = '__all__'

class WithdrawSerializer(serializers.ModelSerializer):
    class Meta:
        model = Withdraw
        fields = '__all__'
