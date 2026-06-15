from django.db import models
from to_do_lst.models.base_model import BaseModel


class Type(BaseModel):
    name = models.CharField(max_length=100, verbose_name='Название')

    class Meta:
        verbose_name = 'Тип'
        verbose_name_plural = 'Типы'
        db_table = 'types'

    def __str__(self):
        return self.name