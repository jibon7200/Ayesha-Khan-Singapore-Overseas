from django.db import models
from agents.models import Agent
from datetime import date, timedelta


class Passport(models.Model):
    agent = models.ForeignKey(
        Agent,
        on_delete=models.CASCADE,
        related_name="passports"
    )

    full_name = models.CharField(max_length=200)
    passport_number = models.CharField(max_length=50, unique=True)
    date_of_birth = models.DateField()
    issue_date = models.DateField()
    expiry_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def expiry_status(self):
        today = date.today()

        if self.expiry_date < today:
            return "Expired"
        elif self.expiry_date <= today + timedelta(days=180):
            return "Expiring Soon"

        return "Valid"

    def _str_(self):
        return f"{self.full_name} ({self.passport_number})"