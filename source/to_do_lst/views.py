from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View
from django.views.generic import TemplateView

from to_do_lst.models.task import Task
from .forms import TaskForm


class TaskListView(TemplateView):
    template_name = 'tasks/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tasks'] = Task.objects.all().order_by('-created_at')
        return context

class TaskDetailView(TemplateView):
    template_name = 'tasks/view.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['task'] = get_object_or_404(Task, pk=self.kwargs['pk'])
        return context

class TaskCreateView(View):
    def get(self, request):
        form = TaskForm()
        context = {'form': form, 'button_text': 'Создать'}
        return render(request, 'tasks/create_task.html', context)

    def post(self, request):
        form = TaskForm(request.POST or None)
        if form.is_valid():
            form.save()
            return redirect('list')
        context = {'form': form, 'button_text': 'Создать'}
        return render(request, 'tasks/create_task.html', context)

class TaskUpdateView(View):
    def dispatch(self, request, *args, **kwargs):
        self.task = get_object_or_404(Task, pk=kwargs['pk'])
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        form = TaskForm(instance=self.task)
        context = {'form': form, 'button_text': 'Сохранить'}
        return render(request, 'tasks/update.html', context)

    def post(self, request, *args, **kwargs):
        form = TaskForm(request.POST or None, instance=self.task)
        if form.is_valid():
            form.save()
            return redirect('detail', pk=self.task.pk)
        context = {'form': form, 'button_text': 'Сохранить'}
        return render(request, 'tasks/update.html', context)

class TaskDeleteView(View):
    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        return render(request, 'tasks/delete.html', {'task': task})

    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.delete()
        return redirect('list')
