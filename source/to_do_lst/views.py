from django.shortcuts import render, redirect

from .models import Task


def task_list(request):
    tasks = Task.objects.all()
    context = {'tasks': tasks}
    return render(request, 'index.html', context)

def create_task(request):
    if request.method == 'POST':
        Task.objects.create(
            description=request.POST.get('description'),
            status=request.POST.get('status'),
            deadline=request.POST.get('deadline')
        )
        return redirect('/')
    return render(request, 'create_task.html')

def delete_task(request):
    task_id = request.GET.get('id')
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect('/')

