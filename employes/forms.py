from django import forms
from .models import Employe

class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = '__all__'
        widgets = {
            'date_embauche': forms.DateInput(attrs={'type': 'date'}),
        }