from django.contrib import admin

from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("actor_email", "action", "target_type", "timestamp", "ip_address")
    list_filter = ("action", "target_type", "timestamp", "actor_role")
    search_fields = ("actor_email", "action", "target_type", "target_id", "ip_address")
    readonly_fields = ("timestamp",)
    date_hierarchy = "timestamp"
