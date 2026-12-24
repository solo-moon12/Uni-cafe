from django.db import models
from menu.models import MenuItem
# Create your models here.

class OrderInfo(models.Model):
    customer=models.CharField(max_length=255)
    order_date=models.DateField()
    status=models.CharField(max_length=255)

    def __str__(self):
        return self.customer

class OrderItem(models.Model):
    order=models.ForeignKey(OrderInfo,on_delete=models.CASCADE)
    menu_item=models.ForeignKey(MenuItem,on_delete=models.PROTECT)
    quantity=models.IntegerField()

    def __str__(self):
        return str(self.menu_item)
