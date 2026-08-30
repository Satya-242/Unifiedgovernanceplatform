from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/auth/", include("apps.accounts.urls", namespace="accounts")),
    path("api/v1/municipalities/", include("apps.municipalities.urls", namespace="municipalities")),
    path("api/v1/departments/", include("apps.departments.urls", namespace="departments")),
    path("api/v1/services/", include("apps.services.urls", namespace="services")),
    path("api/v1/notifications/", include("apps.notifications.urls", namespace="notifications")),
    path("api/v1/audit/", include("apps.audit.urls", namespace="audit")),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
