from django.contrib import admin

from atm_system_api.models import Customer, Deposit, SendMoney, Withdraw, Account



# Register your models here.
admin.site.register(Customer)
admin.site.register(Account)
admin.site.register(Deposit)
admin.site.register(SendMoney)
admin.site.register(Withdraw)