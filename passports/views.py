from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

from .models import Passport
from .forms import PassportForm


def passport_list(request):
    query = request.GET.get("q", "")

    passports = Passport.objects.select_related("agent").all()

    if query:
        passports = passports.filter(
            Q(full_name__icontains=query) |
            Q(passport_number__icontains=query) |
            Q(agent_name_icontains=query)
        )

    passports = passports.order_by("-created_at")

    context = {
        "passports": passports,
        "query": query,
    }
    

    return render(request, "passports/passport_list.html", context)


def passport_add(request):
    if request.method == "POST":
        form = PassportForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("passport_list")
    else:
        form = PassportForm()

    context = {
        "form": form
    }

    return render(request, "passports/passport_add.html", context)


def passport_detail(request, pk):
    passport = get_object_or_404(Passport, pk=pk)

    context = {
        "passport": passport
    }

    return render(
        request,
        "passports/passport_detail.html",
        context
    )
def passport_edit(request, pk):
    passport = get_object_or_404(Passport, pk=pk)

    if request.method == "POST":
        form = PassportForm(request.POST, instance=passport)

        if form.is_valid():
            form.save()
            return redirect("passport_list")
    else:
        form = PassportForm(instance=passport)

    context = {
        "form": form,
        "passport": passport,
    }

    return render(request, "passports/passport_add.html", context)

def passport_delete(request, pk):
    passport = get_object_or_404(Passport, pk=pk)

    if request.method == "POST":
        passport.delete()
        return redirect("passport_list")

    return render(
        request,
        "passports/passport_confirm_delete.html",
        {"passport": passport},
    )