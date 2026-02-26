from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.db.models import Sum, F
from members.models import Member
from roles.models import Role
from events.models import Event
from contributions.models import Contribution
from attendance.models import Attendance


from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages




# Restrict access to superusers only
def is_admin(user):
    return user.is_superuser

@login_required
@user_passes_test(is_admin)
def dashboard_view(request):
    # Financial stats
    total_expected = Contribution.objects.aggregate(total=Sum("amount"))["total"] or 0
    total_received = Contribution.objects.aggregate(total=Sum("amount_paid"))["total"] or 0
    total_balance = total_expected - total_received

    # Attendance stats
    total_attendance_records = Attendance.objects.count()
    total_present = Attendance.objects.filter(is_present=True).count()
    attendance_percentage = (
        (total_present / total_attendance_records * 100) if total_attendance_records > 0 else 0
    )

    # Members stats
    total_members = Member.objects.count()
    members_with_balances = Member.objects.annotate(
        total_amount=Sum("contributions__amount"),
        total_paid=Sum("contributions__amount_paid")
    ).annotate(
        balance=F("total_amount") - F("total_paid")
    ).filter(balance__gt=0)
    members_without_contributions = Member.objects.filter(contributions__isnull=True)

    # Roles stats
    total_roles = Role.objects.count()
    roles = Role.objects.select_related("member").all()

    # Upcoming events
    upcoming_events = Event.objects.order_by("date", "time")[:5]

    # Attendance summary (last 5 records)
    attendance_records = Attendance.objects.select_related("member", "event").order_by("-marked_at")[:5]

    context = {
        "total_expected": total_expected,
        "total_received": total_received,
        "total_balance": total_balance,
        "attendance_percentage": round(attendance_percentage, 2),
        "total_members": total_members,
        "members_with_balances": members_with_balances,
        "members_without_contributions": members_without_contributions,
        "total_roles": total_roles,
        "roles": roles,
        "upcoming_events": upcoming_events,
        "attendance_records": attendance_records,
    }
    return render(request, "dashboard/index.html", context)



# existing helper
def is_admin(user):
    return user.is_superuser

@login_required
@user_passes_test(is_admin)
def user_create(request):
    """
    In-app user creation using Django's UserCreationForm.
    Adds bootstrap form-control classes to widgets so no extra packages are needed.
    """
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        # ensure bootstrap classes on POST too
        for field in form.fields.values():
            field.widget.attrs.update({"class": "form-control"})
        if form.is_valid():
            user = form.save()
            messages.success(request, f"User '{user.username}' created.")
            return redirect("dashboard:index")
    else:
        form = UserCreationForm()
        for field in form.fields.values():
            field.widget.attrs.update({"class": "form-control"})

    return render(request, "dashboard/user_form.html", {"form": form})
