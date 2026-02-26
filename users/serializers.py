# users/serializers.py
from rest_framework import serializers
from events.models import Event
from contributions.models import Contribution
from notifications.models import Notification

# Serializer for events
class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'date', 'time', 'location', 'is_active']


# Serializer for contributions
class ContributionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contribution
        fields = ['id', 'event', 'amount', 'amount_paid', 'status', 'date_contributed', 'notes']


# Serializer for notifications
class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'title', 'message', 'is_read', 'sent_at', 'event', 'role', 'contribution']