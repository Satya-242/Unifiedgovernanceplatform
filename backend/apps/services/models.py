import uuid

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models import TimeStampedModel


class Service(TimeStampedModel):
    municipality = models.ForeignKey(
        "municipalities.Municipality",
        on_delete=models.CASCADE,
        related_name="services",
        verbose_name=_("Municipality"),
    )
    department = models.ForeignKey(
        "departments.Department",
        on_delete=models.CASCADE,
        related_name="services",
        verbose_name=_("Department"),
    )
    name = models.CharField(max_length=255, verbose_name=_("Name"))
    code = models.CharField(max_length=50, verbose_name=_("Code"))
    description = models.TextField(blank=True, verbose_name=_("Description"))
    category = models.CharField(max_length=100, blank=True, verbose_name=_("Category"))
    fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name=_("Fee"),
    )
    processing_days = models.IntegerField(verbose_name=_("Processing Days"))
    required_documents = models.TextField(blank=True, verbose_name=_("Required Documents"))
    eligibility_criteria = models.TextField(blank=True, verbose_name=_("Eligibility Criteria"))
    is_active = models.BooleanField(default=True, verbose_name=_("Is Active"))

    class Meta:
        verbose_name = _("Service")
        verbose_name_plural = _("Services")

    def __str__(self):
        return f"{self.name} ({self.code})"


class Application(TimeStampedModel):
    class StatusChoices(models.TextChoices):
        SUBMITTED = "SUBMITTED", _("Submitted")
        UNDER_REVIEW = "UNDER_REVIEW", _("Under Review")
        APPROVED = "APPROVED", _("Approved")
        REJECTED = "REJECTED", _("Rejected")
        ON_HOLD = "ON_HOLD", _("On Hold")
        COMPLETED = "COMPLETED", _("Completed")
        CANCELLED = "CANCELLED", _("Cancelled")

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="applications",
        verbose_name=_("Service"),
    )
    applicant = models.ForeignKey(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="applications",
        verbose_name=_("Applicant"),
    )
    application_no = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        verbose_name=_("Application No"),
    )
    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.SUBMITTED,
        verbose_name=_("Status"),
    )
    submitted_at = models.DateTimeField(auto_now_add=True, verbose_name=_("Submitted At"))
    assigned_officer = models.ForeignKey(
        "departments.Officer",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_applications",
        verbose_name=_("Assigned Officer"),
    )
    notes = models.TextField(blank=True, verbose_name=_("Notes"))
    data = models.JSONField(default=dict, verbose_name=_("Data"))

    class Meta:
        verbose_name = _("Application")
        verbose_name_plural = _("Applications")

    def __str__(self):
        return f"{self.application_no} - {self.status}"


class ApplicationDocument(TimeStampedModel):
    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name="documents",
        verbose_name=_("Application"),
    )
    name = models.CharField(max_length=255, verbose_name=_("Name"))
    document = models.FileField(
        upload_to="applications/documents/",
        verbose_name=_("Document"),
    )
    uploaded_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="uploaded_documents",
        verbose_name=_("Uploaded By"),
    )
    is_verified = models.BooleanField(default=False, verbose_name=_("Is Verified"))
    verification_notes = models.TextField(blank=True, verbose_name=_("Verification Notes"))

    class Meta:
        verbose_name = _("Application Document")
        verbose_name_plural = _("Application Documents")

    def __str__(self):
        return self.name


class Workflow(TimeStampedModel):
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="workflows",
        verbose_name=_("Service"),
    )
    name = models.CharField(max_length=255, verbose_name=_("Name"))
    steps_count = models.IntegerField(default=1, verbose_name=_("Steps Count"))

    class Meta:
        verbose_name = _("Workflow")
        verbose_name_plural = _("Workflows")

    def __str__(self):
        return self.name


class WorkflowStep(TimeStampedModel):
    workflow = models.ForeignKey(
        Workflow,
        on_delete=models.CASCADE,
        related_name="steps",
        verbose_name=_("Workflow"),
    )
    step_number = models.IntegerField(verbose_name=_("Step Number"))
    name = models.CharField(max_length=255, verbose_name=_("Name"))
    role_required = models.CharField(max_length=100, verbose_name=_("Role Required"))
    department = models.ForeignKey(
        "departments.Department",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="workflow_steps",
        verbose_name=_("Department"),
    )
    description = models.TextField(blank=True, verbose_name=_("Description"))

    class Meta:
        verbose_name = _("Workflow Step")
        verbose_name_plural = _("Workflow Steps")
        ordering = ["step_number"]

    def __str__(self):
        return f"Step {self.step_number}: {self.name}"
