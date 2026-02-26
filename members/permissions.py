from rest_framework.permissions import BasePermission, SAFE_METHODS
from .models import Member

class IsAdminOrReadOnly(BasePermission):
    """
    Admin can do any action, regular members can only read
    """
    def has_permission(self, request, view):
        return True
    
    def has_object_permission(self, request, view, obj):
        # Allow GET requests
        if request.method in SAFE_METHODS:
            return True
        
        # Write permissions are for admin only
        # request.user may be a Django User; try to map to Member
        if hasattr(request.user, 'role'):
            return request.user.role == 'admin'
        member = Member.objects.filter(username=getattr(request.user, 'username', None)).first() or Member.objects.filter(email=getattr(request.user, 'email', None)).first()
        return member.role == 'admin' if member else False

class IsAdmin(BasePermission):
    """
    Only admin users can access
    """
    def has_permission(self, request, view):
        if hasattr(request.user, 'role'):
            return request.user.role == 'admin'
        member = Member.objects.filter(username=getattr(request.user, 'username', None)).first() or Member.objects.filter(email=getattr(request.user, 'email', None)).first()
        return member.role == 'admin' if member else False
