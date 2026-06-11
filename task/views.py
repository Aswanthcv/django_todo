from django.shortcuts import render,redirect
from .models import *
from.forms import TaskForm
 
# Create your views here.


def home (request):

  if request.method == 'POST':
    form = TaskForm(request.POST)

    if form.is_valid():
        form.save()
        return redirect('home_url')
  else:
    form = TaskForm()

  get_task = set_task.objects.all  

  context = {
    'get_task':get_task,
    'form':form
  }

  return render(request,'home.html',context)
# def home(request):
#   if request.method == 'POST':
#     name = request.POST.get('name')
#     task = set_task(
#       name=name
#     )
#     task.save()
#     return redirect('home_url')

#   get_task = set_task.objects.all()

#   context = {
#     'get_task':get_task
#   }   

#   return render(request,'home.html',context)  

def delete_task(request,id):
  get_task = set_task.objects.get(id=id)
  get_task.delete()

  return redirect('home_url')

def update_task(request, id):
    get_task = set_task.objects.get(id=id)
    

    if (request.method == "POST"):
        form = TaskForm(request.POST,instance=get_task)
        
        if form.is_valid():
           form.save()
        return redirect('home_url')
    else:
       form = TaskForm(instance=get_task)
    
    # context = {
    #     'get_task': get_task

    # }

    return render(request, 'update.html', {'form': form})