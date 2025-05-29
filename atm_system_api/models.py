from django.contrib.auth.models import AbstractUser
from django.db import models

class Customer(AbstractUser):
    phone_number = models.CharField(max_length=20)
    is_staff = models.BooleanField(default=True)
    created_at = models.DateField(auto_now_add=True)
    class Meta:
        db_table = "customer"

    def __str__(self):
        return f'{self.first_name} {self.last_name} ({self.username})'

class Account(models.Model):
    customer_id = models.OneToOneField(Customer, on_delete=models.CASCADE)
    account_amount = models.FloatField(default=0.00)
    created_at = models.DateField(auto_now_add=True)
    class Meta:
        db_table = "account"

class Deposit(models.Model):
    account_id = models.ForeignKey(Account, on_delete=models.CASCADE)
    deposit_amount = models.FloatField()
    deposit_date = models.DateField(auto_now_add=True)
    class Meta:
        db_table = "deposit"

class Withdraw(models.Model):
    account_id = models.ForeignKey(Account, on_delete=models.CASCADE)
    withdraw_amount = models.FloatField()
    withdraw_date = models.DateField(auto_now_add=True)
    class Meta:
        db_table = "withdraw"

class SendMoney(models.Model):
    account_id = models.ForeignKey(Account, on_delete=models.CASCADE)
    send_amount = models.FloatField()
    receiver_id = models.IntegerField()
    send_date = models.DateField(auto_now_add=True)
    class Meta:
        db_table = "sendmoney"