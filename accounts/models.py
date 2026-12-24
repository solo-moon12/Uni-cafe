from django.db import models
from django.contrib.auth.models import User,Permission,Group
# Create your models here.

class Profile(models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number=models.CharField(max_length=20,blank=True)
    profile_picture=models.FileField(upload_to='profile_pictures/', blank=True, null=True)
    def __str__(self):
        return self.user.username