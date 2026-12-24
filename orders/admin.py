from django.contrib import admin
from .models import OrderInfo,OrderItem
# Register your models here.

class OrdInfAdmin(admin.ModelAdmin):
    list_display=('customer','order_date','status')


class OrdIteAdmin(admin.ModelAdmin):
    list_display=('order','menu_item','quantity')

admin.site.register(OrderInfo,OrdInfAdmin)
admin.site.register(OrderItem,OrdIteAdmin)
