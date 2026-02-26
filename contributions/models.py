from django.db import models
from members.models import Member
from events.models import Event

class Contribution(models.Model):
    STATUS_CHOICES = [
        ("Received", "Received"),
        ("Pending", "Pending"),
    ]

    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="contributions")
    event = models.ForeignKey(Event, on_delete=models.SET_NULL, null=True, blank=True, related_name="contributions")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    date_contributed = models.DateField()
    notes = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def balance(self):
        return self.amount - self.amount_paid

    def __str__(self):
        return f"{self.member.full_name} - {self.amount} ({self.status})"
