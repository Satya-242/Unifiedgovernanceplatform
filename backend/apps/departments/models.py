from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models import TimeStampedModel


class Department(TimeStampedModel):
    municipality = models.ForeignKey(
        "municipalities.Municipality",
        on_delete=models.CASCADE,
        related_name="departments",
        verbose_name=_("Municipality"),
    )
    name = models.CharField(max_length=255, verbose_name=_("Name"))
    code = models.CharField(max_length=50, verbose_name=_("Code"))
    description = models.TextField(blank=True, verbose_name=_("Description"))
    head_name = models.CharField(max_length=255, blank=True, verbose_name=_("Head Name"))
    head_email = models.EmailField(blank=True, verbose_name=_("Head Email"))
    head_phone = models.CharField(max_length=50, blank=True, verbose_name=_("Head Phone"))
    location = models.CharField(max_length=255, blank=True, verbose_name=_("Location"))
    email = models.EmailField(blank=True, verbose_name=_("Email"))
    phone = models.CharField(max_length=50, blank=True, verbose_name=_("Phone"))
    is_active = models.BooleanField(default=True, verbose_name=_("Is Active"))

    class Meta:
        verbose_name = _("Department")
        verbose_name_plural = _("Departments")
        constraints = [
            models.UniqueConstraint(
                fields=["municipality", "code"],
                name="unique_department_code_per_municipality",
            ),
        ]

    def __str__(self):
        return f"{self.name} ({self.code})"


class Officer(TimeStampedModel):
    user = models.OneToOneField(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="officer_profile",
        verbose_name=_("User"),
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="officers",
        verbose_name=_("Department"),
    )
    employee_id = models.CharField(max_length=100, unique=True, verbose_name=_("Employee ID"))
    designation = models.CharField(max_length=255, verbose_name=_("Designation"))
    joining_date = models.DateField(null=True, blank=True, verbose_name=_("Joining Date"))
    is_active = models.BooleanField(default=True, verbose_name=_("Is Active"))

    class Meta:
        verbose_name = _("Officer")
        verbose_name_plural = _("Officers")

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} - {self.designation}"
