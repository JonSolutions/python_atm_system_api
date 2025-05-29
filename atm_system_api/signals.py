# signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Account, Customer
import uuid

@receiver(post_save, sender=Customer)
def create_user_account(sender, instance, created, **kwargs):
    if created:
        Account.objects.create(
             customer_id=instance,
            account_amount = 0.0
            # account_number=str(uuid.uuid4().int)[:10]  # random 10-digit number
        )
