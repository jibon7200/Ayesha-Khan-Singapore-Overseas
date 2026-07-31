from django import forms
from .models import Passport


class PassportForm(forms.ModelForm):
    class Meta:
        model = Passport
        fields = [
            "agent",
            "full_name",
            "passport_number",
            "date_of_birth",
            "issue_date",
            "expiry_date",
        ]

        widgets = {
            "agent": forms.Select(attrs={
                "class": "form-control"
            }),
            "full_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Full Name"
            }),
            "passport_number": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Passport Number"
            }),
            "date_of_birth": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "issue_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "expiry_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
        }