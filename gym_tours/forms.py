from django import forms
from .models import GymTour


class GymTourForm(forms.ModelForm):
    class Meta:
        model = GymTour
        fields = [
            'name',
            'email',
            'phone',
            'preferred_date',
            'message'
        ]

        widgets = {
            'preferred_date': forms.DateInput(
                attrs={'type': 'date'}
            )
        }