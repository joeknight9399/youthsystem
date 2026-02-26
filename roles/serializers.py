from rest_framework import serializers
from .models import Role
from members.serializers import MemberSerializer
from events.serializers import EventSerializer

class RoleSerializer(serializers.ModelSerializer):
    members = MemberSerializer(many=True, read_only=True)
    event = EventSerializer(read_only=True)

    class Meta:
        model = Role
        fields = '__all__'
        read_only_fields = ['created_at']
