from django import forms
from .models import GymInformation


class GymInformationForm(forms.ModelForm):
    class Meta:
        model = GymInformation
        fields = '__all__'

        widgets = {
            'opening_time': forms.TimeInput(attrs={'type': 'time'}),
            'closing_time': forms.TimeInput(attrs={'type': 'time'}),
        }