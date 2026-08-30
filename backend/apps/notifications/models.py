from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models import TimeStampedModel


class Notification(TimeStampedModel):
    class NotificationType(models.TextChoices):
        INFO = "INFO", _("Info")
        WARNING = "WARNING", _("Warning")
        SUCCESS = "SUCCESS", _("Success")
        ERROR = "ERROR", _("Error")

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
        verbose_name=_("Recipient"),
    )
    title = models.CharField(
        max_length=255,
        verbose_name=_("Title"),
    )
    message = models.TextField(
        verbose_name=_("Message"),
    )
    type = models.CharField(
        max_length=20,
        choices=NotificationType.choices,
        default=NotificationType.INFO,
        verbose_name=_("Type"),
    )
    is_read = models.BooleanField(
        default=False,
        verbose_name=_("Is Read"),
    )
    read_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name=_("Read At"),
    )
    action_url = models.CharField(
        max_length=500,
        blank=True,
        default="",
        verbose_name=_("Action URL"),
    )
    related_object_id = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name=_("Related Object ID"),
    )
    related_object_type = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name=_("Related Object Type"),
    )

    class Meta:
        verbose_name = _("Notification")
        verbose_name_plural = _("Notifications")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.recipient}"

    def mark_as_read(self):
        from django.utils import timezone
        if not self.is_read:
            self.is_read = True
            self.read_at = timezone.now()
            self.save(update_fields=["is_read", "read_at"])
