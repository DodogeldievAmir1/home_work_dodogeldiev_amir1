# from django.shortcuts import render
# from .models import Task
#
#
# def task_list(request):
#     tasks = Task.objects.all()
#     context = {'tasks': tasks}
#     return render(request, 'index.html', context)


from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm


def task_list(request):
    tasks = Task.objects.all()
    context = {
        'tasks': tasks
    }
    return render(request, 'index.html', context)


def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        form.save()
        return redirect('task_list')
    else:
        form = TaskForm()

    context = {
        'form': form
    }

    return render(request, 'create_task.html', context)