from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ApplicationDocumentViewSet,
    ApplicationViewSet,
    ServiceViewSet,
    WorkflowStepViewSet,
    WorkflowViewSet,
)

app_name = "services"

router = DefaultRouter()
router.register(r"", ServiceViewSet, basename="service")
router.register(r"applications", ApplicationViewSet, basename="application")
router.register(
    r"applications/(?P<application_pk>\d+)/documents",
    ApplicationDocumentViewSet,
    basename="application-document",
)
router.register(r"documents", ApplicationDocumentViewSet, basename="document")
router.register(r"workflows", WorkflowViewSet, basename="workflow")
router.register(
    r"workflows/(?P<workflow_pk>\d+)/steps",
    WorkflowStepViewSet,
    basename="workflow-step",
)
router.register(r"workflow-steps", WorkflowStepViewSet, basename="workflowstep")

urlpatterns = [
    path("", include(router.urls)),
]

