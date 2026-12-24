from django.contrib import admin
from .models import Category,MenuItem
# Register your models here.

class CatAdmin(admin.ModelAdmin):
    list_display=('name',)

class MenIteAdmin(admin.ModelAdmin):
    list_display=('name','price','category','description','is_available')

admin.site.register(Category,CatAdmin)
admin.site.register(MenuItem,MenIteAdmin)