from django.shortcuts import render
from .models import Ingredient
from django.contrib.auth.decorators import login_required

@login_required
def ingredient_list(request):
    ingredients=Ingredient.objects.all()
    return render(request,'ingredient_list.html',{
        'ingredients':ingredients
    })