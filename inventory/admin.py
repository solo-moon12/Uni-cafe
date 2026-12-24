from django.contrib import admin
from .models import Supplier,Ingredient,Purchase,PurchaseItem
# Register your models here.
class SupAdmin(admin.ModelAdmin):
    list_display=('supplier_name','phone_number','address')

class IngAdmin(admin.ModelAdmin):
    list_display=('name','quantity','unit','min_stock','price')

class PurAdmin(admin.ModelAdmin):
    list_display=('purchase_date','supplier')

class PurIteAdmin(admin.ModelAdmin):
    list_display=('ingredient','purchase', 'quantity','unit_price')

admin.site.register(Supplier,SupAdmin)
admin.site.register(Ingredient,IngAdmin)
admin.site.register(Purchase,PurAdmin)
admin.site.register(PurchaseItem,PurIteAdmin)

