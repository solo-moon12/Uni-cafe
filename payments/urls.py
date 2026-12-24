from django.urls import path
from . import views

urlpatterns=[
    path('paymentlist/',views.payment_list,name='payment_list'),
]