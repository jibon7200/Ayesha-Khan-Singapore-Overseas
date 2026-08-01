from django.db import models
from passports.models import Passport


class Document(models.Model):
    DOCUMENT_TYPES = [
        ("Passport Copy", "Passport Copy"),
        ("Photo", "Photo"),
        ("Visa", "Visa"),
        ("NID", "NID"),
        ("Birth Certificate", "Birth Certificate"),
        ("Other", "Other"),
    ]

    passport = models.ForeignKey(
        Passport,
        on_delete=models.CASCADE,
        related_name="documents"
    )

    document_type = models.CharField(
        max_length=100,
        choices=DOCUMENT_TYPES
    )

    file = models.FileField(
        upload_to="documents/"
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def _str_(self):
        return f"{self.passport.full_name} - {self.document_type}"
