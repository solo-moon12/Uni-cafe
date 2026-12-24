from django.db import models

# Create your models here.
 
class Category(models.Model):
    name=models.CharField(max_length=255)

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    name=models.CharField(max_length=255)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    category=models.ForeignKey(Category,on_delete=models.PROTECT)
    image=models.FileField(upload_to='menu_list/', blank=True, null=True)
    description=models.TextField(blank=True)
    is_available=models.BooleanField(default=True)
    

    def __str__(self):
        return self.name
    