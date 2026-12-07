from django import forms
from .models import Oluvchi

class OluvchForm(forms.ModelForm):
    class Meta:
        model = Oluvchi
        fields = ('ism', 'yosh', 'email')
