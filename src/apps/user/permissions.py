from typing import TYPE_CHECKING

from rest_framework.permissions import BasePermission

if TYPE_CHECKING:
    from apps.user.models import User


class AbstractPermission(BasePermission):
    def _get_user(self, request) -> 'User':
        from apps.user.models import User  # ленивый импорт для assert

        user = request.user
        assert isinstance(user, User)
        return user


class IsAdmin(AbstractPermission):
    """Доступ только админам"""

    def has_permission(self, request, view):
        user = self._get_user(request=request)
        return user.is_admin


class IsStaffOrAdmin(AbstractPermission):
    """Доступ только Стаффу(и соот. Админам)"""

    def has_permission(self, request, view):
        user = self._get_user(request=request)
        return user.is_staff


class IsOwnerOrStaff(AbstractPermission):
    """Доступ владельцу информации или Стаффу(и соот. Админам)"""

    def has_object_permission(self, request, view, obj):
        user = self._get_user(request=request)
        return (user.is_staff) or (obj == request.user)
