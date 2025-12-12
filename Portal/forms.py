from django import forms
from .models import GovernmentServiceApplication

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = GovernmentServiceApplication
        fields = ['full_name', 'email', 'service_type', 'description']
