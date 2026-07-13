from django import forms
from .models import Leave


class LeaveForm(forms.ModelForm):

    class Meta:

        model = Leave

        fields = [
            'leave_type',
            'from_date',
            'to_date',
            'reason'
        ]

        widgets = { 'from_date': forms.DateInput( attrs={'type': 'date'}),
                    'to_date': forms.DateInput(attrs={'type': 'date'}
            )
        }