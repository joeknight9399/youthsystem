from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    venue= models.CharField(max_length=30)
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.title} ({self.date} {self.time})"
