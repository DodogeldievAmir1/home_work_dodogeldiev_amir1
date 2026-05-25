from django.shortcuts import render, redirect

from .models import Task


def task_list(request):
    tasks = Task.objects.all()
    context = {
        'tasks': tasks
    }
    return render(request, 'index.html', context)


def create_task(request):
    if request.method == 'POST':
        description = request.POST.get('description')
        status = request.POST.get('status')
        deadline = request.POST.get('deadline')

        Task.objects.create(description=description, status=status, deadline=deadline)
        return redirect('task_list')
    return render(request, 'create_task.html')

