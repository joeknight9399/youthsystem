from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render
from django.db.models import Sum, F
from members.models import Member
from roles.models import Role
from events.models import Event
from contributions.models import Contribution
from attendance.models import Attendance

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

    # Members with balances
    members_with_balances = Member.objects.annotate(
        total_amount=Sum("contributions__amount"),
        total_paid=Sum("contributions__amount_paid")
    ).annotate(
        balance=F("total_amount") - F("total_paid")
    ).filter(balance__gt=0)

    # Members with no contributions
    members_without_contributions = Member.objects.filter(contributions__isnull=True)

    # Upcoming events
    upcoming_events = Event.objects.order_by("date", "time")[:5]

    # Attendance summary (last 5 records)
    attendance_records = Attendance.objects.select_related("member", "event").order_by("-marked_at")[:5]

    context = {
        "total_expected": total_expected,
        "total_received": total_received,
        "total_balance": total_balance,
        "attendance_percentage": round(attendance_percentage, 2),
        "members_with_balances": members_with_balances,
        "members_without_contributions": members_without_contributions,
        "upcoming_events": upcoming_events,
        "attendance_records": attendance_records,
        "roles": Role.objects.select_related("member").all(),
    }
    return render(request, "dashboard/index.html", context)
