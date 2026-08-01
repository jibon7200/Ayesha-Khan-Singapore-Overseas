from django.shortcuts import render, redirect
from .models import Agent
from .forms import AgentForm


def agent_list(request):
    search = request.GET.get("search")
 
    agents = Agent.objects.all().order_by("-created_at")
 
    if search:
     agents = agents.filter(name__icontains=search)
 
    context = {
     "agents": agents,
     "search": search,
 }
    return render(request, "agents/agent_list.html", context)


def agent_add(request):
    if request.method == "POST":
        form = AgentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("agent_list")

    else:
        form = AgentForm()

    context = {
        "form": form
    }

    return render(request, "agents/agent_add.html", context)
