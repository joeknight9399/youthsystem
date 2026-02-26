from django.urls import path
from .views import AdminLoginView, MemberLoginView, CustomLogoutView

app_name = "users"

urlpatterns = [
    path("admin-login/", AdminLoginView.as_view(), name="admin_login"),
    path("member-login/", MemberLoginView.as_view(), name="member_login"),
    path("logout/", CustomLogoutView.as_view(), name="logout"),
]
