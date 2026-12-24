from django.shortcuts import render

# Create your views here.

def payment_list(request):
    return render(request,'payment_list.html')