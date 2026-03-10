from rest_framework import permissions


class IsEmployerOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Only the employer who posted the job can edit/delete it
        return obj.employer == request.user