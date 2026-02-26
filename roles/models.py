from django.db import models
from members.models import Member

class Role(models.Model):
    name = models.CharField(max_length=100)
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="roles")

    def __str__(self):
        return f"{self.member.full_name} - {self.name}"
