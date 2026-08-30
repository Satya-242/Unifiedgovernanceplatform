from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models import TimeStampedModel


class Role(models.TextChoices):
    CITIZEN = "CITIZEN", _("Citizen")
    BUSINESS_OWNER = "BUSINESS_OWNER", _("Business Owner")
    MUNICIPAL_OFFICER = "MUNICIPAL_OFFICER", _("Municipal Officer")
    DEPARTMENT_ADMIN = "DEPARTMENT_ADMIN", _("Department Admin")
    MUNICIPAL_ADMIN = "MUNICIPAL_ADMIN", _("Municipal Admin")


class User(AbstractUser, TimeStampedModel):
    role = models.CharField(
        max_length=50,
        choices=Role.choices,
        default=Role.CITIZEN,
        verbose_name=_("Role"),
    )
    email = models.EmailField(unique=True, verbose_name=_("Email"))
    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name=_("Phone"),
    )
    municipality = models.ForeignKey(
        "municipalities.Municipality",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="users",
        verbose_name=_("Municipality"),
    )
    is_verified = models.BooleanField(default=False, verbose_name=_("Is Verified"))

    class Meta:
        verbose_name = _("User")
        verbose_name_plural = _("Users")

    def __str__(self):
        return self.username


class CitizenProfile(TimeStampedModel):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="citizen_profile",
        verbose_name=_("User"),
    )
    first_name = models.CharField(max_length=100, verbose_name=_("First Name"))
    last_name = models.CharField(max_length=100, verbose_name=_("Last Name"))
    date_of_birth = models.DateField(null=True, blank=True, verbose_name=_("Date of Birth"))
    gender = models.CharField(max_length=10, blank=True, verbose_name=_("Gender"))
    address = models.TextField(verbose_name=_("Address"))
    ward = models.ForeignKey(
        "municipalities.Ward",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="citizen_profiles",
        verbose_name=_("Ward"),
    )
    national_id = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True,
        verbose_name=_("National ID"),
    )

    class Meta:
        verbose_name = _("Citizen Profile")
        verbose_name_plural = _("Citizen Profiles")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()


class BusinessProfile(TimeStampedModel):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="business_profile",
        verbose_name=_("User"),
    )
    business_name = models.CharField(max_length=200, verbose_name=_("Business Name"))
    registration_no = models.CharField(
        max_length=100,
        unique=True,
        verbose_name=_("Registration Number"),
    )
    business_type = models.CharField(max_length=100, verbose_name=_("Business Type"))
    registered_address = models.TextField(verbose_name=_("Registered Address"))
    ward = models.ForeignKey(
        "municipalities.Ward",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="business_profiles",
        verbose_name=_("Ward"),
    )
    tax_id = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=_("Tax ID"),
    )
    contact_person = models.CharField(max_length=200, verbose_name=_("Contact Person"))

    class Meta:
        verbose_name = _("Business Profile")
        verbose_name_plural = _("Business Profiles")

    def __str__(self):
        return self.business_name
