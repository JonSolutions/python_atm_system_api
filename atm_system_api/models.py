from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import AbstractUser
from django.db import models

class Customer(AbstractUser):
    phone_number = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} - {self.phone_number}"

class Deposit(models.Model):
    deposit_amount = models.FloatField()
    deposit_from = models.CharField(max_length=100)
    deposit_date = models.DateField(auto_now_add=True)

class Withdraw(models.Model):
    withdraw_amount = models.FloatField()
    withdraw_to = models.CharField(max_length=100)
    withdraw_date = models.DateField(auto_now_add=True)

class SendMoney(models.Model):
    send_amount = models.FloatField()
    send_to = models.CharField(max_length=100)
    send_date = models.DateField(auto_now_add=True)