from django.contrib import admin
from .models import Role

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("name", "member")
    search_fields = ("name", "member__full_name", "member__email")
    list_filter = ("name",)
