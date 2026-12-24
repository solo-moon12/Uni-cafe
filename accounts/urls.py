from django.urls import path

from . import views

urlpatterns=[
    path('',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('register/',views.register_view,name='register'),
    path('profile/', views.profile_view, name='profile'),
    path('cashier_dashboard/',views.cashier_view,name='cashier_dashboard'),
    path('customer_dashboard/',views.customer_view,name='customer_dashboard'),
    path('kitchen_dashboard/',views.kitchen_view,name='kitchen_dashboard'),
    path('waiter_dashboard/',views.waiter_view,name='waiter_dashboard'),
    path('owner_dashboard/',views.owner_view,name='owner_dashboard'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),

]