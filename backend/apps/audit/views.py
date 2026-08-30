from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import AuditLog
from .serializers import AuditLogSerializer


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = AuditLog.objects.all()
        actor_email = self.request.query_params.get("actor_email")
        if actor_email:
            queryset = queryset.filter(actor_email__icontains=actor_email)

        action = self.request.query_params.get("action")
        if action:
            queryset = queryset.filter(action=action)

        target_type = self.request.query_params.get("target_type")
        if target_type:
            queryset = queryset.filter(target_type__icontains=target_type)

        municipality = self.request.query_params.get("municipality")
        if municipality:
            queryset = queryset.filter(municipality_id=municipality)

        return queryset
