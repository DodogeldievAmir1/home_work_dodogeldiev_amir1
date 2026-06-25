from django.db import models
from to_do_lst.models.base_model import BaseModel


class Project(BaseModel):
    name = models.CharField(max_length=255,verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    start_date = models.DateField(verbose_name='Дата начала')
    end_date = models.DateField(null=True,blank=True,verbose_name='Дата окончания')

    class Meta:
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'
        db_table = 'projects'

    def __str__(self):
        return self.name