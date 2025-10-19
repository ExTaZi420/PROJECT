from django.shortcuts import render, redirect, get_object_or_404
from .models import Task 
from .forms import TaskForm
# Create your views here.
def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm

    return render(request, 'task_list.html', {'tasks': tasks, 'tasform': form})



def complete_task(requeest, task_id):
    task = get_object_or_404(Task, task_id)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task_list')

