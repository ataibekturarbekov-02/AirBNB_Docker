from rest_framework.permissions import BasePermission, SAFE_METHODS



class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        if request.method in SAFE_METHODS:
            return True

        owner = getattr(obj, 'owner', None) or getattr(obj, 'author', None)
        return owner == request.user
