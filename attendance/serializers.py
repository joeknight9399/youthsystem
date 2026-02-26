from rest_framework import serializers
from .models import Attendance
from members.serializers import MemberSerializer
from events.serializers import EventSerializer

class AttendanceSerializer(serializers.ModelSerializer):
    member = MemberSerializer(read_only=True)
    event = EventSerializer(read_only=True)
    marked_by = MemberSerializer(read_only=True)
    
    class Meta:
        model = Attendance
        fields = '__all__'
        read_only_fields = ['member', 'event', 'marked_by', 'marked_at']
