import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'To_Do_List.settings')
django.setup()

from django.core import serializers
from to_do_lst.models import Task, Status, Type, Project
from django.contrib.auth.models import User


data = serializers.serialize(
    'json',
    list(Status.objects.all()) +
    list(Type.objects.all()) +
    list(Project.objects.all()) +
    list(Task.objects.all()),
    indent=2
)
with open('fixtures/tasks.json', 'w', encoding='utf-8') as f:
    f.write(data)


users = serializers.serialize('json', User.objects.all(), indent=2)
with open('fixtures/users.json', 'w', encoding='utf-8') as f:
    f.write(users)

print('Фикстуры созданы успешно')