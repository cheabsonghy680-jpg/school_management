from django import forms
from .models import SchoolClass

class ClassForm(forms.ModelForm):
    class Meta:
        model = SchoolClass
        fields = '__all__'