from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404

from contributions.models import Contribution
from attendance.models import Attendance
from roles.models import Role
from events.models import Event
from .models import Member

@login_required(login_url="/users/member-login/")
def member_dashboard(request):
    # Get the logged-in user's Member profile (OneToOneField with User)
    member = request.user.member  

    # Fetch related data
    contributions = Contribution.objects.filter(member=member)

    # Attendance linked only to member
    attendance = Attendance.objects.filter(member=member).select_related("member")

    # Roles linked only to member
    roles = Role.objects.filter(member=member).select_related("member")

    # Upcoming events (next 5)
    events = Event.objects.all().order_by("date")[:5]

    context = {
        "member": member,
        "contributions": contributions,
        "attendance": attendance,
        "roles": roles,
        "events": events,
    }

    return render(request, "members/member_dashboard.html", context)


def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)
    return render(request, "members/member_detail.html", {"member": member})
