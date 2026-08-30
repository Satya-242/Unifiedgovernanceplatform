from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from apps.departments.models import Department, Officer
from apps.departments.serializers import DepartmentSerializer, OfficerSerializer


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["municipality"]


class OfficerViewSet(viewsets.ModelViewSet):
    queryset = Officer.objects.all()
    serializer_class = OfficerSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["department"]
