from django.shortcuts import render, redirect, get_object_or_404

from to_do_lst.models.task import Task
from .forms import TaskForm


def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    context = {'tasks': tasks}
    return render(request, 'tasks/index.html', context)

def create_task(request):
    form = TaskForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('list')
    context = {'form': form, 'button_text': 'Создать'}
    return render(request, 'tasks/create_task.html', context)

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
    return redirect('list')

def detail_page(request, pk):
    task = get_object_or_404(Task, pk=pk)
    context = {'task': task}
    return render(request, 'tasks/view.html', context)

def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('detail', pk=task.pk)
    context = {'form': form, 'button_text': 'Сохранить'}
    return render(request, 'tasks/update.html', context)