from django import forms
from .models import Oluvchi
from .models import Sotuvchi
from .models import Mahsulot

class OluvchiForm(forms.ModelForm):
    class Meta:
        model = Oluvchi
        fields = ('ism', 'yosh', 'email')

class SotuvchiForm(forms.ModelForm):
    class Meta:
        model = Sotuvchi
        fields = ('ism', 'familya', 'yosh', 'email')

class Mahsulotform(forms.ModelForm):
    class Meta:
        model = Mahsulot
        fields = ('nom', 'narh','rang','oluvchi','sotuvchi')