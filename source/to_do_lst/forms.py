from django import forms
from .models import Task
from django.core.validators import MaxLengthValidator


class TaskForm(forms.ModelForm):
    description = forms.CharField(
        label='Описание',
        validators=[MaxLengthValidator(20, message='Описание не должно превышать 20 символов!')],
        error_messages={
            'required': 'Описание не должно быть пустым!',
        },
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Task
        fields = ['description', 'detailed_description', 'status', 'deadline']
        widgets = {
            'detailed_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'deadline': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
