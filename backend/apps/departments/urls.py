from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import DepartmentViewSet, OfficerViewSet

app_name = "departments"

router = DefaultRouter()
router.register(r"", DepartmentViewSet, basename="department")
router.register(r"officers", OfficerViewSet, basename="officer")

urlpatterns = [
    path("", include(router.urls)),
]

