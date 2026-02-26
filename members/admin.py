from django.contrib import admin
from .models import Member
from django.contrib import admin


admin.site.site_header = "Ndaro-ini Youth System Administration"
admin.site.site_title = "Youth System Admin"
admin.site.index_title = "Welcome to the Youth System Backend"

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "user_link", "contact", "created_at")
    search_fields = ("full_name", "email", "user_link__username")
    list_filter = ("created_at",)
    ordering = ("-created_at",)
