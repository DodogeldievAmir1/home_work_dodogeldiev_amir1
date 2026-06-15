from django.db import migrations


def transfer_types(apps, schema_editor):
    Task = apps.get_model('to_do_lst', 'Task')

    for task in Task.objects.all():
        if task.type_old:
            task.types.set([task.type_old])


def rollback_transfer(apps, schema_editor):
    Task = apps.get_model('to_do_lst', 'Task')

    for task in Task.objects.all():
        first_type = task.types.first()

        if first_type:
            task.type_old = first_type
            task.save()


class Migration(migrations.Migration):

    dependencies = [
        ('to_do_lst', '0008_task_types'),
    ]

    operations = [
        migrations.RunPython(transfer_types,rollback_transfer)
    ]
