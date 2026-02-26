from django.urls import path
from . import views

app_name = "contributions"

urlpatterns = [
    path("dashboard/", views.contributions_dashboard, name="dashboard"),
    path("", views.contribution_list, name="contribution_list"),
    path("add/", views.contribution_create, name="contribution_create"),
    path("<int:pk>/", views.contribution_detail, name="contribution_detail"),
    path("<int:pk>/edit/", views.contribution_update, name="contribution_update"),
    path("<int:pk>/delete/", views.contribution_delete, name="contribution_delete"),
]
