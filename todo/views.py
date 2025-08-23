from django.shortcuts import redirect, render
from django.http import HttpResponse
from . models import Task

def addTask(request):
    task = request.POST['task']   # this "task" is nothing but the name attribute of the input field which we set in home.html
    Task.objects.create(task=task)
    return redirect('home')

 