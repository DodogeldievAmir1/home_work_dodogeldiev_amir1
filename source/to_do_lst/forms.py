from django import forms
from .models import Task, Type, Status


class TaskForm(forms.ModelForm):
    summary = forms.CharField(
        label='Краткое описание',
        error_messages={
            'required': 'Краткое описание не должно быть пустым!',
        },
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    type = forms.ModelChoiceField(
        queryset=Type.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'}))

    status = forms.ModelChoiceField(
        queryset=Status.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'})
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
