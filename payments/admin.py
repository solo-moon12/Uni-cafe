from django.contrib import admin
from .models import Payment
# Register your models here.

class PayAdmin(admin.ModelAdmin):
    list_display=('order','amount','payment_method','payment_date','status')

admin.site.register(Payment,PayAdmin)