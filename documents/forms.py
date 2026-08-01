from django import forms
from .models import Document


class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = [
            "passport",
            "document_type",
            "file",
        ]

        widgets = {
            "passport": forms.Select(attrs={
                "class": "form-control"
            }),

            "document_type": forms.Select(attrs={
                "class": "form-control"
            }),

            "file": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }