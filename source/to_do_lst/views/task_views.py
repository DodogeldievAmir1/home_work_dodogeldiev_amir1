from django.shortcuts import redirect, get_object_or_404
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy

from to_do_lst.models import Task, Project
from to_do_lst.forms import TaskForm


class TaskDetailView(DetailView):
    model = Task
    template_name = 'tasks/view.html'
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(is_deleted=False)

class TaskUpdateView(UpdateView):
    model = Task
    template_name = 'tasks/update.html'
    form_class = TaskForm
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(is_deleted=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['back_url'] = reverse('task_detail',kwargs={'pk': self.object.pk})
        return context

    def get_success_url(self):
        return reverse('task_detail', kwargs={'pk': self.object.pk})

class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'tasks/delete.html'
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(is_deleted=False)

    def get_success_url(self):
        return reverse('project_detail', kwargs={'pk': self.object.project.pk})

    # def delete(self, request, *args, **kwargs):
    #     self.object = self.get_object()
    #     self.object.is_deleted = True
    #     self.object.save()
    #     return redirect(self.get_success_url())
    def form_valid(self, form):
        self.object.is_deleted = True
        self.object.save()
        return redirect(self.get_success_url())

class TaskInProjectCreateView(CreateView):
    model = Task
    template_name = 'tasks/create_task.html'
    form_class = TaskForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['project'] = get_object_or_404(
            Project, pk=self.kwargs.get('pk')
        )
        context['back_url'] = reverse(
            'project_detail',
            kwargs={'pk': self.kwargs.get('pk')}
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
