from django.db import models
from to_do_lst.models.base_model import BaseModel


class Task(BaseModel):
    summary = models.CharField(max_length=255, verbose_name='Краткое описание')
    description = models.TextField(null=True, blank=True, verbose_name='Полное описание')
    status = models.ForeignKey('to_do_lst.Status', on_delete=models.PROTECT, related_name='tasks', verbose_name='Статус')
    types = models.ManyToManyField('to_do_lst.Type', related_name='tasks', verbose_name='Типы', blank=True)
    project = models.ForeignKey(
        'to_do_lst.Project',
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name='Проект',
    ),
    is_deleted = models.BooleanField(default=False,verbose_name='Удалён')

    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
        db_table = 'tasks'

    def __str__(self):
        return self.summary
