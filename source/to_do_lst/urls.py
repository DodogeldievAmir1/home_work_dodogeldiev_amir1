from django.urls import path
from .views import TaskListView, TaskCreateView, TaskDeleteView, TaskDetailView, TaskUpdateView


urlpatterns = [
    path('', TaskListView.as_view(), name='list'),
    path('create/', TaskCreateView.as_view(), name='create_task'),
    path('delete/<int:pk>/', TaskDeleteView.as_view(), name='delete_task'),
    path('task/<int:pk>/', TaskDetailView.as_view(), name='detail'),
    path('update/<int:pk>/', TaskUpdateView.as_view(), name='update'),
]