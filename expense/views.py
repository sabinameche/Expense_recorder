from django.shortcuts import render,redirect
from .forms import CreateForm
from .models import CreateModel
# Create your views here.
def home(request):
    return render(request,'expense/home.html')
def main(request):
    all_data=CreateModel.objects.all()
    return render(request,'expense/main.html',{'all_data':all_data})
def create_expense(request):
    if request.method=="POST":
        form=CreateForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form=CreateForm()
    return render(request,'expense/create_expense.html',{'form':form})

def update_data(request,id):
    updated_data=CreateModel.objects.get(id=id)
    if request.method=="POST":
        form=CreateForm(request.POST,request.FILES,instance=updated_data)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form=CreateForm(instance=updated_data)
    return render(request,'expense/update.html',{'form':form})

def delete(request,id):
    if request.method=="POST":
        data=CreateModel.objects.get(id=id)
        data.delete()
    return redirect('home')

