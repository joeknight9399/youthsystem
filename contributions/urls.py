from django.urls import path
from . import views

app_name = "contributions"

urlpatterns = [
    path("dashboard/", views.contributions_dashboard, name="dashboard"),
]
