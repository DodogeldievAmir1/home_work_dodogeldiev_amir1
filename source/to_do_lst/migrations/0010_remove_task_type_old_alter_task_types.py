from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('to_do_lst', '0009_auto_20260615_2235'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='task',
            name='type_old',
        ),
        migrations.AlterField(
            model_name='task',
            name='types',
            field=models.ManyToManyField(blank=True, related_name='tasks', to='to_do_lst.type', verbose_name='Типы'),
        ),
    ]
