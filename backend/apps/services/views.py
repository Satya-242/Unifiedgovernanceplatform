from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from apps.services.models import (
    Service,
    Application,
    ApplicationDocument,
    Workflow,
    WorkflowStep,
)
from apps.services.serializers import (
    ServiceSerializer,
    ApplicationSerializer,
    ApplicationDocumentSerializer,
    WorkflowSerializer,
    WorkflowStepSerializer,
)


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["municipality", "department", "category", "is_active"]


class ApplicationViewSet(viewsets.ModelViewSet):
    serializer_class = ApplicationSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["service", "applicant", "status", "assigned_officer"]

    def get_queryset(self):
        queryset = Application.objects.all()
        service_pk = self.kwargs.get("service_pk")
        if service_pk:
            queryset = queryset.filter(service_id=service_pk)
        return queryset

    def perform_create(self, serializer):
        serializer.save(applicant=self.request.user)


class ApplicationDocumentViewSet(viewsets.ModelViewSet):
    serializer_class = ApplicationDocumentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["application", "uploaded_by", "is_verified"]

    def get_queryset(self):
        queryset = ApplicationDocument.objects.all()
        application_pk = self.kwargs.get("application_pk")
        if application_pk:
            queryset = queryset.filter(application_id=application_pk)
        return queryset

    def perform_create(self, serializer):
        serializer.save(uploaded_by=self.request.user)


class WorkflowViewSet(viewsets.ModelViewSet):
    serializer_class = WorkflowSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["service"]

    def get_queryset(self):
        queryset = Workflow.objects.all()
        service_pk = self.kwargs.get("service_pk")
        if service_pk:
            queryset = queryset.filter(service_id=service_pk)
        return queryset


class WorkflowStepViewSet(viewsets.ModelViewSet):
    serializer_class = WorkflowStepSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["workflow", "department"]

    def get_queryset(self):
        queryset = WorkflowStep.objects.all()
        workflow_pk = self.kwargs.get("workflow_pk")
        if workflow_pk:
            queryset = queryset.filter(workflow_id=workflow_pk)
        return queryset
