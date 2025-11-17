from django.shortcuts import render,redirect, get_object_or_404
from .models import *
from .forms import TaskForm

# create and read
def task_list(request):
    tasks = Task.objects.all()
    
    if request.method == "POST":
        form = TaskForm(request.POST)
        
        if form.is_valid():
            form.save()
            return redirect('/')
        
    else :
        form = TaskForm()
        
    context = {'tasks' : tasks , 'form' : form}
    
    return render(request,'task_list.html',context)

def update_task(request,pk):
    task = get_object_or_404(Task,id=pk)
    form = TaskForm(instance=task)
    
    if(request.method == 'POST'):
        form = TaskForm(request.POST , instance=task)
        if form.is_valid():
            form.save()
            return redirect('/')
    return render(request,'update_task.html',{'form':form})
        
        
def delete_task(request,pk):
    task = get_object_or_404(Task,id=pk)
    if(request.method == 'POST'):
        task.delete()
        return redirect('/')
    return render(request,'delete_task.html',{'task':task})