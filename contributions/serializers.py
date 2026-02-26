from rest_framework import serializers
from .models import Contribution
from members.serializers import MemberSerializer
from events.serializers import EventSerializer

class ContributionSerializer(serializers.ModelSerializer):
    member = MemberSerializer(read_only=True)
    event = EventSerializer(read_only=True)
    balance = serializers.SerializerMethodField()
    
    class Meta:
        model = Contribution
        fields = '__all__'
        read_only_fields = ['member', 'date_contributed', 'updated_at']
    
    def get_balance(self, obj):
        return float(obj.amount - obj.amount_paid)
