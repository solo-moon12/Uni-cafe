
from django.urls import path
from . import views

urlpatterns=[
    path('ingredientlist',views.ingredient_list,name='ingredient_list'),
]