from django.db import models

# Create your models here.
class Supplier(models.Model):
    supplier_name=models.CharField(max_length=255)
    phone_number=models.CharField(max_length=255)
    address=models.CharField(max_length=255)

    def __str__(self):
            return self.supplier_name
    
class Ingredient(models.Model):
    name=models.CharField(max_length=255)
    quantity=models.DecimalField(max_digits=10,decimal_places=2)
    unit=models.CharField(max_length=20)
    min_stock=models.IntegerField()
    price=models.DecimalField(max_digits=10,decimal_places=3)
    supplier=models.ManyToManyField(Supplier)

    def __str__(self):
        return self.name

class Purchase(models.Model):
    purchase_date=models.DateField()
    supplier=models.ForeignKey(Supplier,on_delete=models.PROTECT)
    
    def __str__(self):
            return str(self.purchase_date)

    
class PurchaseItem(models.Model):
    ingredient=models.ForeignKey(Ingredient,on_delete=models.PROTECT )
    purchase=models.ForeignKey(Purchase,on_delete=models.CASCADE)  
    quantity=models.DecimalField(max_digits=4,decimal_places=3)
    unit_price=models.DecimalField(max_digits=10,decimal_places=3)

    def __str__(self):
            return str(self.ingredient)
    
