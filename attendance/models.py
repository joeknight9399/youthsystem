from django.db import models
from members.models import Member
from events.models import Event

class Attendance(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="attendance_records")
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="attendance_records")
    is_present = models.BooleanField(default=False)
    marked_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.member.full_name} - {self.event.title} ({'Present' if self.is_present else 'Absent'})"
