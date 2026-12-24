from django.urls import path
from . import views

urlpatterns=[
    path('create/',views.create_order,name='create_order'),
    path('myorders/',views.my_orders,name='my_orders'),
    path('orderlist/',views.order_list,name='order_list'),
]