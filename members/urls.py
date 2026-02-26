from django.urls import path
from . import views


urlpatterns = [
    # Member dashboard (personalized view after login)
    path("dashboard/", views.member_dashboard, name="member_dashboard"),

    # Member detail page
    path("<int:pk>/", views.member_detail, name="member_detail"),
]