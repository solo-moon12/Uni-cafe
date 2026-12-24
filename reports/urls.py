from django.urls import path
from . import views

urlpatterns = [
    path('dailysales/', views.daily_sales, name='daily_sales'),
    path('low-stock/', views.low_stock, name='low_stock'),
    path('popular-items/', views.popular_item, name='popular_items'),
    path('revenue/', views.revenue, name='revenue'),
]