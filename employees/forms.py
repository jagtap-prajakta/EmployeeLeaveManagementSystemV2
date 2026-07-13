from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):    #stores employee details

    class Meta:

        model = Employee

        fields = [
            'employee_id',
            'name',
            'email',
            'department',
            'mobile_number',
            'date_of_joining'
        ]

        widgets = { 'date_of_joining': forms.DateInput(attrs={'type': 'date'}) }


class EmployeeUserForm(forms.Form):    #saves login details

    username = forms.CharField(max_length=100)
    password = forms.CharField(
        widget=forms.PasswordInput()
    )