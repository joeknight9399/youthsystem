from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.dashboard_view, name="index"),
    path("", views.dashboard_view, name="dashboard_view"),
    path("users/add/", views.user_create, name="user_create"),
]
