from django.db import models
from django.contrib.auth.models import User

class Member(models.Model):
    user_link = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    contact=models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    username = models.CharField(max_length=150, unique=True, null=True, blank=True)

    def __str__(self):
        return self.full_name
