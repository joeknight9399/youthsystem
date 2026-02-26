from django.shortcuts import render
from .models import Role

def role_list(request):
    roles = Role.objects.select_related("member").all().order_by("name")
    return render(request, "roles/role_list.html", {"roles": roles})
