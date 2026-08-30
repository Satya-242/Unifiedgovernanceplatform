from rest_framework.permissions import BasePermission


class IsMunicipalAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.role == user.Role.MUNICIPAL_ADMIN)


class IsDepartmentAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and user.role in (user.Role.DEPARTMENT_ADMIN, user.Role.MUNICIPAL_ADMIN)
        )


class IsOfficer(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and user.role
            in (
                user.Role.MUNICIPAL_OFFICER,
                user.Role.DEPARTMENT_ADMIN,
                user.Role.MUNICIPAL_ADMIN,
            )
        )


class IsCitizen(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.role == user.Role.CITIZEN)


class IsBusinessOwner(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.role == user.Role.BUSINESS_OWNER)


class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        user_field = getattr(obj, "user", None)
        if user_field is None:
            owner = getattr(obj, "owner", None)
            user_field = owner
        return bool(request.user and request.user.is_authenticated and user_field == request.user)
