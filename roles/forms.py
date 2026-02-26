from django import forms
from .models import RoleAssignment
from members.models import Member
from events.models import Event

class RoleAssignmentForm(forms.ModelForm):
    class Meta:
        model = RoleAssignment
        fields = ['member', 'event', 'role_name', 'description']
        widgets = {
            'member': forms.Select(attrs={'class': 'form-control'}),
            'event': forms.Select(attrs={'class': 'form-control'}),
            'role_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter role name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Optional description', 'rows': 3}),
        }