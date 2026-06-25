from django import forms
from .models import Task, Type, Status, Project
from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible
from django.core.validators import BaseValidator


@deconstructible
class MinLengthValidator(BaseValidator):
    message = "Минимальное количество символов %(limit_value)d"
    code = "too_short"

    def compare(self, a, b):
        return a < b

    def clean(self, value):
        return len(value)

@deconstructible
class MaxLengthValidator(BaseValidator):
    message = 'Максимальное количество символов %(limit_value)d'
    code = 'too_long'

    def compare(self, a, b):
        return a > b

    def clean(self, value):
        return len(value)

class TaskForm(forms.ModelForm):
    summary = forms.CharField(
        label='Краткое описание',
        validators=[MinLengthValidator(5)],
        error_messages={
            'required': 'Краткое описание не должно быть пустым!',
        },
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    description = forms.CharField(
        label='Полное описание',
        required=False,
        validators=[MaxLengthValidator(500)],
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
    )

    types = forms.ModelMultipleChoiceField(
        queryset=Type.objects.all(),
        widget=forms.CheckboxSelectMultiple(),
        label='Типы'
    )

    status = forms.ModelChoiceField(
        queryset=Status.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = Task
        fields = ['summary', 'description', 'status', 'types']
        labels = {
            'status': 'Статус',
            'types': 'Тип',
        }

    def clean(self):
        cleaned_data = super().clean()
        summary = cleaned_data.get('summary')
        description = cleaned_data.get('description')

        if summary and description and summary == description:
            raise ValidationError('Полное описание не должно совпадать с кратким!')
        return cleaned_data

class ProjectForm(forms.ModelForm):
    name = forms.CharField(
        label='Название',
        widget=forms.TextInput(attrs={'class':'form-control'})
    )
    description = forms.CharField(
        label='Описание',
        widget=forms.Textarea(attrs={'class':'form-control', 'rows': 3})
    )
    start_date = forms.DateField(
        label='Дата начала',
        widget=forms.DateInput(attrs={'class':'form-control', 'type': 'date'}, format='%Y-%m-%d')
    )
    end_date = forms.DateField(
        label='Дата окончания',
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}, format='%Y-%m-%d')
    )

    class Meta:
        model = Project
        fields = ['name', 'description', 'start_date', 'end_date']

class SimpleSearchForm(forms.Form):
    search = forms.CharField(
        max_length=100,
        required=False,
        label='Поиск',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Поиск...'
        })
    )