from django.shortcuts import render
from .models import Attendance

def attendance_list(request):
    records = Attendance.objects.select_related("member", "event").all().order_by("-marked_at")
    return render(request, "attendance/attendance_list.html", {"records": records})
