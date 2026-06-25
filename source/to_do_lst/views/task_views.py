from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View, TemplateView, FormView, CreateView
from django.urls import reverse

from to_do_lst.models import Task, Project
from to_do_lst.forms import TaskForm


class TaskDetailView(TemplateView):
    template_name = 'tasks/view.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['task'] = get_object_or_404(Task, pk=self.kwargs['pk'])
        return context

class TaskUpdateView(FormView):
    template_name = 'tasks/update.html'
    form_class = TaskForm

    def dispatch(self, request, *args, **kwargs):
        self.task = get_object_or_404(Task, pk=kwargs['pk'])
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['task'] = self.task
        return context

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['instance'] = self.task
        return kwargs

    def form_valid(self, form):
        self.task = form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('task_detail', kwargs={'pk': self.task.pk})

class TaskDeleteView(View):
    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        return render(request, 'tasks/delete.html', {'task': task})

    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        project_pk = task.project.pk
        task.delete()
        return redirect('project_detail', pk=project_pk)

class TaskInProjectCreateView(CreateView):
    model = Task
    template_name = 'tasks/create_task.html'
    form_class = TaskForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['project'] = get_object_or_404(
            Project, pk=self.kwargs.get('pk')
        )
        return context

    def form_valid(self, form):
        project = get_object_or_404(Project, pk=self.kwargs.get('pk'))
        form.instance.project = project
        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            'project_detail',
            kwargs={'pk': self.object.project.pk}
        )
