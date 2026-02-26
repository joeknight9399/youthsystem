from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("member", "event", "is_present", "marked_at")
    search_fields = ("member__full_name", "event__title")
    list_filter = ("is_present", "event__date")
