from django import forms
from .models import Teacher

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}), # Change 'date_of_birth' if your field is named differently
            'address': forms.Textarea(attrs={'rows': 3}),
        }