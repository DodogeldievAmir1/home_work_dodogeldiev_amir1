from django.urls import path
from .views import task_list, create_task, delete_task


urlpatterns = [
    path('', task_list),
    path('create/', create_task),
    path('delete/', delete_task),
]