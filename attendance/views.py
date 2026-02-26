from django.shortcuts import render, get_object_or_404, redirect
from .models import Attendance
from .forms import AttendanceForm

def attendance_list(request):
    records = Attendance.objects.select_related("member", "event").all().order_by("-marked_at")
    return render(request, "attendance/list.html", {"records": records})

def attendance_detail(request, pk):
    record = get_object_or_404(Attendance, pk=pk)
    return render(request, "attendance/detail.html", {"record": record})

def attendance_create(request):
    if request.method == "POST":
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("attendance:attendance_list")
    else:
        form = AttendanceForm()
    return render(request, "attendance/form.html", {"form": form})

def attendance_update(request, pk):
    record = get_object_or_404(Attendance, pk=pk)
    if request.method == "POST":
        form = AttendanceForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect("attendance:attendance_list")
    else:
        form = AttendanceForm(instance=record)
    return render(request, "attendance/form.html", {"form": form})

def attendance_delete(request, pk):
    record = get_object_or_404(Attendance, pk=pk)
    if request.method == "POST":
        record.delete()
        return redirect("attendance:attendance_list")
    return render(request, "attendance/confirm_delete.html", {"record": record})
