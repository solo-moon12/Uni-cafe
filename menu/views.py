from django.shortcuts import render
from .models import MenuItem,Category
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def menu_list(request):
    menu_items=MenuItem.objects.filter(is_available=True)
    categories=Category.objects.all()
    return render(request,'menu_list.html',{'menu_items':menu_items,'categories':categories})


