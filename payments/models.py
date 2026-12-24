from django.db import models
from orders.models import OrderInfo
# Create your models here.

class Payment(models.Model):
    order=models.ForeignKey(OrderInfo,on_delete=models.PROTECT)
    amount=models.DecimalField(max_digits=10,decimal_places=3)
    payment_method=models.CharField(max_length=255)
    payment_date=models.DateField()
    status=models.CharField(max_length=255)

    def __str__(self):
        return f"{self.order} - {self.payment_method} - {self.payment_date}"

