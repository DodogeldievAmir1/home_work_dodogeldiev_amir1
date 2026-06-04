from django.urls import path
from .views import task_list, create_task, delete_task, detail_page, update_task


urlpatterns = [
    path('', task_list, name='list'),
    path('create/', create_task, name='create_task'),
    path('delete/<int:pk>/', delete_task, name='delete_task'),
    path('task/<int:pk>/', detail_page, name='detail'),
    path('update/<int:pk>/', update_task, name='update'),
]