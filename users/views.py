from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy

class AdminLoginView(LoginView):
    template_name = "users/admin_login.html"

    def get_success_url(self):
        return reverse_lazy("dashboard:dashboard_view")

class MemberLoginView(LoginView):
    template_name = "users/member_login.html"

    def get_success_url(self):
        return reverse_lazy("members:member_dashboard")

class CustomLogoutView(LogoutView):
    next_page = reverse_lazy("users:member_login")
