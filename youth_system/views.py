from django.views import View
from django.shortcuts import render
from django.utils.timezone import now

from events.models import Event
from roles.models import Role
from contributions.models import Contribution
from attendance.models import Attendance

# youth_system/views.py
from attendance.models import Attendance

class DashboardView(View):
    def get(self, request):
        upcoming_events = Event.objects.filter(date__gte=now().date()).order_by("date", "time")
        roles = Role.objects.select_related("member").all()
        contributions = Contribution.objects.select_related("member").order_by("-date_contributed")
        attendance_records = Attendance.objects.select_related("member", "event").order_by("-marked_at")


        return render(request, "dashboard.html", {
            "upcoming_events": upcoming_events,
            "roles": roles,
            "contributions": contributions,
            "attendance_records": attendance_records,
        })

