from django.db import migrations
from datetime import date


def create_project_and_link_tasks(apps, schema_editor):
    Project = apps.get_model('to_do_lst', 'Project')
    Task = apps.get_model('to_do_lst', 'Task')
    project = Project.objects.create(name='Тестовый проект',description='Проект создан автоматически при миграции',start_date=date.today())

    Task.objects.all().update(project=project)


def rollback(apps, schema_editor):
    Project = apps.get_model('to_do_lst', 'Project')
    Task = apps.get_model('to_do_lst', 'Task')

    Task.objects.all().update(project=None)
    Project.objects.filter(name='Тестовый проект').delete()


class Migration(migrations.Migration):
    dependencies = [
        ('to_do_lst', '0011_project_task_project'),
    ]

    operations = [
        migrations.RunPython(create_project_and_link_tasks, rollback),
    ]