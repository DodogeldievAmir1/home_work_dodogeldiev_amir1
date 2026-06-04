from django.db import models


class Task(models.Model):
    STATUS_CHOICES = [('new', 'Новая'), ('in_progress', 'В процессе'), ('done', 'Сделано'),]

    description = models.TextField(verbose_name='Описание')

    detailed_description = models.TextField(null=True, blank=True, verbose_name='Подробное описание')

    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='new')

    deadline = models.DateField(null=True, blank=True, verbose_name='Дата выполнения')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата редактирования")

    def __str__(self):
        return self.description