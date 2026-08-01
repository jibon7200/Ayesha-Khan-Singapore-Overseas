from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from agents.models import Agent
from passports.models import Passport
from documents.models import Document
from datetime import date, timedelta

@login_required(login_url="login")
def dashboard(request):
    total_agents = Agent.objects.count()
    total_passports = Passport.objects.count()
    total_documents = Document.objects.count()

    recent_passports = Passport.objects.order_by("-created_at")[:5]
    recent_documents = Document.objects.order_by("-uploaded_at")[:5]

    expiring_passports = Passport.objects.filter(
        expiry_date__lte=date.today() + timedelta(days=30),
        expiry_date__gte=date.today()
    )
    expired_passports = Passport.objects.filter(
    expiry_date__lt=date.today()
    )

    context = {
        "total_agents": total_agents,
        "total_passports": total_passports,
        "total_documents": total_documents,
        "recent_passports": recent_passports,
        "recent_documents": recent_documents,
        "expiring_passports": expiring_passports,
        "expired_passports": expired_passports,
        "today": date.today(),
    }

    return render(request, "dashboard/dashboard.html", context)
    
