from django.contrib import admin
from .models import Passport


@admin.register(Passport)
class PassportAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "full_name",
        "passport_number",
        "agent",
        "issue_date",
        "expiry_date",
        "created_at",
    )

    search_fields = (
        "full_name",
        "passport_number",
        "agent__name",
    )

    list_filter = (
        "agent",
        "issue_date",
        "expiry_date",
    )

    ordering = (
        "-created_at",
    )
    
