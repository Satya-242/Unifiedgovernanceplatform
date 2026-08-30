from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.filters import OrderingFilter, SearchFilter

from .models import Municipality, Ward
from .serializers import MunicipalitySerializer, WardSerializer


class MunicipalityViewSet(viewsets.ModelViewSet):
    serializer_class = MunicipalitySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["country", "state_province", "city", "is_active"]
    search_fields = ["name", "code", "city", "mayor_name"]
    ordering_fields = ["name", "code", "population", "area_km2", "created_at"]

    def get_queryset(self):
        return Municipality.objects.filter(is_deleted=False)


class WardViewSet(viewsets.ModelViewSet):
    serializer_class = WardSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["municipality", "ward_number"]
    search_fields = ["name", "code", "councillor_name"]
    ordering_fields = ["name", "code", "ward_number", "population", "area_km2", "created_at"]

    def get_queryset(self):
        queryset = Ward.objects.filter(is_deleted=False)
        municipality_id = self.kwargs.get("municipality_pk")
        if municipality_id:
            queryset = queryset.filter(municipality_id=municipality_id)
        return queryset
