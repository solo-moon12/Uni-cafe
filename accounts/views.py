from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate,logout
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
from .models import Profile
from .forms import UserUpdateForm, ProfileUpdateForm
# Create your views here.


def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect_users(user)
    
    return render(request,'login.html')


def register_view(request):
    form=UserCreationForm()
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            customer_group,created=Group.objects.get_or_create(
                name='customer'
            )
            user.groups.add(customer_group)
            return redirect('login')
        
    return render(request,'register.html',{'form':form})

def logout_view(request):
    logout(request)
    return redirect('login')





@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    return render(request, 'profile.html', {
        'profile': profile
    })


@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('profile')

    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=profile)

    return render(request, 'edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })


def redirect_users(user):
    if user.groups.filter(name='owner').exists():
        return redirect('owner_dashboard')
    elif user.groups.filter(name='cashier').exists():
        return redirect('cashier_dashboard')
    elif user.groups.filter(name='waiter').exists():
        return redirect('waiter_dashboard')
    elif user.groups.filter(name='kitchen').exists():
        return redirect('kitchen_dashboard')
    elif user.groups.filter(name='customer').exists():
        return redirect('customer_dashboard')

    return redirect('login')

@login_required
def owner_view(request): 
    if request.user.groups.filter(name='owner').exists():
        return render(request,'owner_dashboard.html')
    return redirect_users(request.user)


@login_required
def cashier_view(request):
    
    if request.user.groups.filter(name='cashier').exists():
        return render(request,'cashier_dashboard.html')

    return redirect_users(request.user)
    

    


@login_required
def customer_view(request):
    if request.user.groups.filter(name='customer').exists():
        return render(request,'customer_dashboard.html')

    return redirect_users(request.user)
   


@login_required
def kitchen_view(request):
    if request.user.groups.filter(name='kitchen').exists():
        return render(request,'kitchen_dashboard.html')

    return redirect_users(request.user)
    

@login_required
def waiter_view(request):
    if request.user.groups.filter(name='waiter').exists():
        return render(request,'waiter_dashboard.html')

    return redirect_users(request.user)
    

