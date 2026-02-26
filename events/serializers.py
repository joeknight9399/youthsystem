from rest_framework import serializers
from .models import Event
from members.serializers import MemberSerializer

class EventSerializer(serializers.ModelSerializer):
    created_by = MemberSerializer(read_only=True)
    
    class Meta:
        model = Event
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at', 'updated_at']
