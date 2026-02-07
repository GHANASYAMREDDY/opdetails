from django import forms
from .models import Patient, OPVisit
#
# from django import forms
# from .models import Patient


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'age', 'gender', 'phone', 'address']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['gender'].choices = [('','Select Gender')] + list(self.fields['gender'].choices)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
            if field.widget.__class__.__name__ != 'Select':
                field.widget.attrs['placeholder'] = f"Enter {field.label}"




class OPVisitForm(forms.ModelForm):
    class Meta:
        model = OPVisit
        fields = ['visit_date']
        widgets = {
            'visit_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'placeholder': 'Select OP Date'})
        }