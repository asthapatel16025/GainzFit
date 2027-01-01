from django import forms
from .models import PersonalTraining


class PersonalTrainingForm(forms.ModelForm):
    class Meta:
        model = PersonalTraining
        fields = [
            'member',
            'trainer',
            'session_date',
            'session_time',
            'duration',
            'goals'
        ]

        widgets = {
            'session_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'session_time': forms.TimeInput(
                attrs={'type': 'time'}
            )
        }