from django.shortcuts import render, redirect, get_object_or_404

from .models import Task


def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    context = {'tasks': tasks}
    return render(request, 'index.html', context)

def create_task(request):
    if request.method == 'POST':
        Task.objects.create(
            description=request.POST.get('description'),
            detailed_description=request.POST.get('detailed_description'),
            status=request.POST.get('status'),
            deadline=request.POST.get('deadline')
        )
        return redirect('list')
    context = {'status_choices': Task.STATUS_CHOICES}
    return render(request, 'create_task.html', context)

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
    return redirect('list')

def detail_page(request, pk):
    task = get_object_or_404(Task, pk=pk)
    context = {'task': task}
    return render(request, 'view.html', context)

def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.description = request.POST.get('description')
        task.detailed_description = request.POST.get('detailed_description')
        task.status = request.POST.get('status')
        task.deadline = request.POST.get('deadline')
        task.save()
        return redirect('list')
    context = {'task': task, 'status_choices': Task.STATUS_CHOICES}
    return render(request, 'update.html', context)