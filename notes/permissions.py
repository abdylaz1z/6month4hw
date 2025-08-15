from rest_framework import permissions

class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Разрешение на изменение/удаление только для владельца или admin
    """
    def has_object_permission(self, request, view, obj):
        user = request.user
        return user.is_authenticated and (obj.owner == user or user.role == 'admin')
