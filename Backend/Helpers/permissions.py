"""
═══════════════════════════════════════════════════════════════
CrimeWatch — DRF Custom Permission Classes
═══════════════════════════════════════════════════════════════
IsAdmin:   allows only ADMIN role
IsOfficer: allows OFFICER and ADMIN roles

Applied to API Views as: permission_classes = [IsAdmin] or [IsOfficer]
⚠️  Works with frontend middleware.ts — both enforce same rules.
═══════════════════════════════════════════════════════════════
"""
from rest_framework.permissions import BasePermission
from Data.Enums.UserRole import UserRole


class IsAdmin(BasePermission):
    """
    Allows access only to users with ADMIN role.
    Used for: user management, audit logs, system settings.
    """
    message = 'Access restricted to administrators only.'

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and hasattr(request.user, 'role')
            and request.user.role == UserRole.ADMIN
        )


class IsOfficer(BasePermission):
    """
    Allows access to users with OFFICER or ADMIN role.
    ADMIN inherits all OFFICER permissions.
    Used for: crime records, map, heatmap, predictions.
    """
    message = 'Access restricted to police officers and administrators.'

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and hasattr(request.user, 'role')
            and request.user.role in [UserRole.OFFICER, UserRole.ADMIN]
        )
