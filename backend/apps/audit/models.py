from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


class AuditLog(models.Model):
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs",
        verbose_name=_("Actor"),
    )
    actor_email = models.CharField(
        max_length=255,
        verbose_name=_("Actor Email"),
    )
    actor_role = models.CharField(
        max_length=100,
        verbose_name=_("Actor Role"),
    )
    action = models.CharField(
        max_length=50,
        verbose_name=_("Action"),
    )
    target_type = models.CharField(
        max_length=255,
        verbose_name=_("Target Type"),
    )
    target_id = models.CharField(
        max_length=255,
        verbose_name=_("Target ID"),
    )
    municipality = models.ForeignKey(
        "municipalities.Municipality",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Municipality"),
    )
    ip_address = models.CharField(
        max_length=45,
        null=True,
        blank=True,
        verbose_name=_("IP Address"),
    )
    user_agent = models.TextField(
        null=True,
        blank=True,
        verbose_name=_("User Agent"),
    )
    data = models.JSONField(
        null=True,
        blank=True,
        verbose_name=_("Data"),
    )
    timestamp = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Timestamp"),
        db_index=True,
    )

    class Meta:
        verbose_name = _("Audit Log")
        verbose_name_plural = _("Audit Logs")
        ordering = ["-timestamp"]
        indexes = [
            models.Index(fields=["timestamp"]),
            models.Index(fields=["action"]),
            models.Index(fields=["target_type", "target_id"]),
            models.Index(fields=["actor_email"]),
        ]

    def __str__(self):
        return f"{self.actor_email} - {self.action} on {self.target_type}:{self.target_id}"
