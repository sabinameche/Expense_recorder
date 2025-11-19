from django.shortcuts import render,redirect
from .forms import RegisterForm,LoginForm
from django.contrib.auth import login,authenticate,logout
# Create your views here.


# registering the new user
def register(request):
    if request.method=="POST":
        form=RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form=RegisterForm()
    return render(request,'account/register.html',{'form':form})

# logging in the existing user
def auth_login(request):
    if request.method=="POST":
        form=LoginForm(request.POST)
        username=request.POST["username"]
        password=request.POST["password"]
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('main')
        else:
            return redirect('register')
    else:
        form=LoginForm()
    return render(request,'account\login.html',{'form':form})

# logout 
def auth_logout(request):
    logout(request)
    return redirect('home')