from rest_framework.permissions import BasePermission, SAFE_METHODS


class DocumentRBAC(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.role == "admin":
            return True
        if user.role == "editor":
            return request.method in ("GET", "HEAD", "OPTIONS", "POST", "PUT", "PATCH")
        if user.role == "viewer":
            return request.method in SAFE_METHODS
        return False
    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view)