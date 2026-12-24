from django.shortcuts import render
from .models import OrderInfo
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def create_order(request):
    return render(request,'create_order.html')
@login_required
def my_orders(request):
    return render(request,'my_orders.html')

@login_required
def order_list(request):
    orders=OrderInfo.objects.all()
    return render(request,'order_list.html',{
        'orders':orders
    })