from rest_framework import serializers
from django.contrib.auth.hashers import make_password
import secrets
import string
from .models import Member
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings

class MemberSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = Member
        fields = '__all__'
    
    def create(self, validated_data):
        raw_password = validated_data.pop('password', None)
        # create member with hashed password
        if raw_password is None:
            raise serializers.ValidationError({'password': 'This field is required.'})
        validated_data['password'] = make_password(raw_password)
        member = super().create(validated_data)

        # ensure a Django User exists for authentication
        username = member.username
        if username:
            user, created = User.objects.get_or_create(username=username, defaults={'email': member.email})
            if raw_password:
                user.set_password(raw_password)
            user.is_active = True
            user.save()
            # send credentials email (development: console)
            try:
                send_mail(
                    subject=f"Your account for {settings.DEFAULT_FROM_EMAIL}",
                    message=f"Hello {member.full_name},\n\nYour account has been created.\nUsername: {username}\nPlease use your password to login.\n",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[member.email],
                    fail_silently=True,
                )
            except Exception:
                pass
        return member
    
    def update(self, instance, validated_data):
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data['password'])
        return super().update(instance, validated_data)

class UserSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Member
        fields = ['full_name', 'email', 'password', 'phone', 'gender', 'role', 'username']
        read_only_fields = ['username']
    
    def generate_password(self, length=12):
        """Generate a random password"""
        characters = string.ascii_letters + string.digits + string.punctuation
        return ''.join(secrets.choice(characters) for _ in range(length))
    
    def create(self, validated_data):
        # If no password provided, generate one
        raw_password = validated_data.get('password')
        if not raw_password:
            raw_password = self.generate_password()
            validated_data['password'] = raw_password

        # use MemberSerializer flow to create member and corresponding Django User
        validated_data['password'] = make_password(raw_password)
        member = super().create(validated_data)

        # create Django User for authentication
        username = member.username
        if username:
            user, created = User.objects.get_or_create(username=username, defaults={'email': member.email})
            user.set_password(raw_password)
            user.is_active = True
            user.save()
            # send credentials email with generated password
            try:
                send_mail(
                    subject=f"Your account for {settings.DEFAULT_FROM_EMAIL}",
                    message=f"Hello {member.full_name},\n\nYour account has been created.\nUsername: {username}\nPassword: {raw_password}\nPlease change your password after login.",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[member.email],
                    fail_silently=True,
                )
            except Exception:
                pass

        return member
