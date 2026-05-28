from django.shortcuts import render, redirect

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
    return render(request, 'create_task.html')

def delete_task(request, pk):
    Task.objects.get(pk=pk).delete()
    return redirect('list')

