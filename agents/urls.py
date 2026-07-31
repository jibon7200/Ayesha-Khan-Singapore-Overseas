from django.urls import path
from . import views

urlpatterns = [
    path("", views.agent_list, name="agent_list"),
    path("add/", views.agent_add, name="agent_add"),
]