# events/forms.py
from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'event_type', 'date', 'venue']
        widgets = {
            'date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }