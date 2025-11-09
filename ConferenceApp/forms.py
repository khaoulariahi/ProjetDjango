from django import forms
from .models import Conference

class ConferenceModel(forms.ModelForm):
    class Meta:
        
        model = Conference
        fields = ['name', 'theme', 'decription', 'location', 'start_date', 'end_date']
        labels = {
            'name': 'titre de la conférence',
            'theme': 'thématique',
            'decription': 'description',
            'location': 'Location',
            'start_date': 'date début de la conférence',
            'end_date': 'date fin de la conférence',
        }
        widgets = {
            'name': forms.TextInput(
            attrs={'placeholder': 'titre de la conférence'}),
            'start_date': forms.DateInput(
            attrs={
                'type': 'date',
                'placeholder': 'date de début'}),
            'end_date': forms.DateInput(
            attrs={
                'type': 'date',
                'placeholder': 'date de fin'}),
        }
       