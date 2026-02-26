from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from datetime import date

from members.models import MemberUserLink
from events.models import Event
from attendance.models import Attendance, AttendanceRole
from contributions.models import Contribution
from notifications.models import Notification

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def member_dashboard_api(request):
    try:
        link = MemberUserLink.objects.get(user=request.user)
        member = link.member

        # Member info
        member_info = {
            "full_name": member.full_name,
            "username": member.username,
            "email": member.email,
            "role": member.role if hasattr(member, 'role') else None,
        }

        # Attendance records
        attendance_qs = Attendance.objects.filter(member=member)
        attendance_records = [
            {"event": att.event.title, "date": att.event.date, "status": att.status}
            for att in attendance_qs
        ]

        # Roles assigned
        roles_qs = AttendanceRole.objects.filter(member=member)
        roles_assigned = [
            {"event": role.event.title, "role_name": role.role_name}
            for role in roles_qs
        ]

        # Notifications
        notifications_qs = Notification.objects.filter(member=member).order_by('-created_at')
        notifications = [
            {"message": note.description, "created_at": note.created_at}
            for note in notifications_qs
        ]

        # Contributions
        contributions_qs = Contribution.objects.filter(member=member)
        contributions = [
            {
                "event": contrib.event.title,
                "amount": contrib.amount,
                "date": contrib.date_contributed
            }
            for contrib in contributions_qs
        ]

        # Upcoming events
        upcoming_events_qs = Event.objects.filter(date__gte=date.today()).order_by('date')
        upcoming_events = [
            {"title": ev.title, "date": ev.date, "time": ev.time, "location": ev.location}
            for ev in upcoming_events_qs
        ]

        data = {
            "member_info": member_info,
            "attendance_records": attendance_records,
            "roles_assigned": roles_assigned,
            "notifications": notifications,
            "contributions": contributions,
            "upcoming_events": upcoming_events,
        }

        return Response(data)

    except MemberUserLink.DoesNotExist:
        return Response({"error": "Member not found"}, status=404)