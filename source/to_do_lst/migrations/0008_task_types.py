from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('to_do_lst', '0007_rename_type_task_type_old'),
    ]

    operations = [
        migrations.AddField(
            model_name='task',
            name='types',
            field=models.ManyToManyField(blank=True, related_name='many_tasks', to='to_do_lst.type', verbose_name='Типы'),
        ),
    ]
