from django.shortcuts import render
from django.db.models import Sum, F, Count
from orders.models import OrderInfo,OrderItem
from inventory.models import Ingredient
from django.db import models
from django.db.models.functions import TruncDate
from payments.models import Payment
# Create your views here.

def daily_sales(request):
    report_day=request.GET.get('reportday')
    orders=OrderInfo.objects.filter(order_date=report_day)
    total_orders=orders.count()
    status=orders.filter(status='completed')
    completed_orders=status.count()
    cancelled_orders=orders.filter(status='cancelled').count()
    items=OrderItem.objects.filter(order__in=status)
    
    total_items=items.aggregate(Sum('quantity'))['quantity__sum'] or 0
    items_new=items.annotate(total=F('quantity')*F('menu_item__price'))
    sales_amount=sum(it.total for it in items_new)

    return render(request,'daily_sales.html',{'total_items':total_items,
                                       'sales_amount':sales_amount,
                                       'total_orders':total_orders,
                                       'completed_orders':completed_orders,
                                       'cancelled_orders':cancelled_orders})


def low_stock(request):

    low_stock_items=Ingredient.objects.filter(
        quantity__lte=models.F('min_stock')
    )
    return render(request,'low_stock.html',{
        'low_stock_items':low_stock_items
    })

def popular_item(request):
    popular_items=OrderItem.objects.values(
        'menu_item__name',
        'menu_item__category__name',
        'menu_item__price'
    ).annotate(total_sold=Sum('quantity')).order_by('-total_sold')[:5]
    return render(request,'popular_items.html',{
        'popular_items': popular_items
    })


def revenue(request):
    completed=Payment.objects.filter(status='completed')
    total_revenue=completed.aggregate(
        total=Sum('amount')
    )['total'] or 0

    completed_payments=completed.count()
    revenue_records=completed.annotate(
        date=TruncDate('payment_date')
    ).values('date').annotate(
        payment_count=Count('id'),
        total_revenue=Sum('amount')
    ).order_by('-date')

    return render(request,'revenue.html',{
        'total_revenue':total_revenue,
        'completed_payments':completed_payments,
        'revenue_records':revenue_records
    })