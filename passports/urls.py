from django.urls import path
from . import views

urlpatterns = [
    path("", views.passport_list, name="passport_list"),
    path("add/", views.passport_add, name="passport_add"),
    path("<int:pk>/", views.passport_detail, name="passport_detail"),
    path("<int:pk>/edit/", views.passport_edit, name="passport_edit"),
    path("<int:pk>/delete/", views.passport_delete, name="passport_delete"),
]