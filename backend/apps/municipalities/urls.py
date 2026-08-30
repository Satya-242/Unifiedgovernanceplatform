from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import MunicipalityViewSet, WardViewSet

app_name = "municipalities"

router = DefaultRouter()
router.register(r"", MunicipalityViewSet, basename="municipality")
router.register(r"(?P<municipality_pk>\d+)/wards", WardViewSet, basename="municipality-ward")
router.register(r"wards", WardViewSet, basename="ward")

urlpatterns = [
    path("", include(router.urls)),
]

