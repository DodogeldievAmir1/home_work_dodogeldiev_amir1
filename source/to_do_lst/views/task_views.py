from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, get_object_or_404
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse

from to_do_lst.models import Task, Project
from to_do_lst.forms import TaskForm


class TaskDetailView(DetailView):
    model = Task
    template_name = 'tasks/view.html'
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(is_deleted=False)

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    template_name = 'tasks/update.html'
    form_class = TaskForm
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(is_deleted=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['back_url'] = reverse('to_do_lst:task_detail',kwargs={'pk': self.object.pk})
        return context

    def get_success_url(self):
        return reverse('to_do_lst:task_detail', kwargs={'pk': self.object.pk})

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'tasks/delete.html'
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(is_deleted=False)

    def get_success_url(self):
        return reverse('to_do_lst:project_detail', kwargs={'pk': self.object.project.pk})

    def form_valid(self, form):
        self.object.is_deleted = True
        self.object.save()
        return redirect(self.get_success_url())

class TaskInProjectCreateView(LoginRequiredMixin, CreateView):
    model = Task
    template_name = 'tasks/create_task.html'
    form_class = TaskForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['project'] = get_object_or_404(
            Project, pk=self.kwargs.get('pk')
        )
        context['back_url'] = reverse(
            'to_do_lst:project_detail',
            kwargs={'pk': self.kwargs.get('pk')}
        )
        return context

    def form_valid(self, form):
        project = get_object_or_404(Project, pk=self.kwargs.get('pk'))
        form.instance.project = project
        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            'to_do_lst:project_detail',
            kwargs={'pk': self.object.project.pk}
        )
