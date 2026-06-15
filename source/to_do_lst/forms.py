from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    summary = forms.CharField(
        label='Краткое описание',
        error_messages={
            'required': 'Краткое описание не должно быть пустым!',
        },
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Task
        fields = ['summary', 'description', 'status', 'type']
        widgets = {
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'type': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'description': 'Полное описание',
            'status': 'Статус',
            'type': 'Тип',
        }
