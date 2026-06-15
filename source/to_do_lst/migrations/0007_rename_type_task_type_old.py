from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('to_do_lst', '0006_add_status_type_and_update_task'),
    ]

    operations = [
        migrations.RenameField(
            model_name='task',
            old_name='type',
            new_name='type_old',
        ),
    ]
