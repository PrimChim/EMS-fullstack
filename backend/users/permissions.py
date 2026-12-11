from rest_framework import permissions


class IsAdmin(permissions.BasePermission):
    """
    Allows access only to admin users (role == ADMIN or is_superuser).
    """

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user and user.is_authenticated and (user.is_admin or user.is_superuser)
        )


class IsOrganizer(permissions.BasePermission):
    """
    Allows access to organizers and admins.
    """

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user and user.is_authenticated and user.is_organizer
        )


class IsEventHostOrAdmin(permissions.BasePermission):
    """
    Object-level permission: only the event host (or an admin) can
    edit/delete an event.
    """

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.is_admin or user.is_superuser:
            return True
        return getattr(obj, "host_id", None) == user.id


class IsGuestOrganizerOrAdmin(permissions.BasePermission):
    """
    Object-level permission for guest records: only event hosts or admins
    can manage check-in / guest lists.
    """

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.is_admin or user.is_superuser:
            return True
        event = getattr(obj, "event", None)
        if event is not None and getattr(event, "host_id", None) == user.id:
            return True
        return False
