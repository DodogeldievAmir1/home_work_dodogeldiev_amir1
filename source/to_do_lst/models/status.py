from django.db import models
from to_do_lst.models.base_model import BaseModel


class Status(BaseModel):
    name = models.CharField(max_length=100, verbose_name='Название')

    class Meta:
        verbose_name = 'Статус'
        verbose_name_plural = 'Статусы'
        db_table = 'statuses'

    def __str__(self):
        return self.name