from django.contrib.gis.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models import SoftDeletableModel, TimeStampedModel


class Municipality(TimeStampedModel, SoftDeletableModel):
    name = models.CharField(_("Name"), max_length=255)
    code = models.CharField(_("Code"), max_length=50, unique=True)
    country = models.CharField(_("Country"), max_length=100)
    state_province = models.CharField(_("State/Province"), max_length=100)
    city = models.CharField(_("City"), max_length=100)
    population = models.IntegerField(_("Population"))
    area_km2 = models.FloatField(_("Area (km²)"))
    boundary = models.GeometryField(_("Boundary"), srid=4326, null=True, blank=True)
    website = models.URLField(_("Website"), max_length=255, blank=True)
    email = models.EmailField(_("Email"), max_length=255, blank=True)
    phone = models.CharField(_("Phone"), max_length=50, blank=True)
    description = models.TextField(_("Description"), blank=True)
    mayor_name = models.CharField(_("Mayor Name"), max_length=255, blank=True)
    established_date = models.DateField(_("Established Date"), null=True, blank=True)
    logo = models.ImageField(_("Logo"), upload_to="municipalities/logos/", null=True, blank=True)
    is_active = models.BooleanField(_("Is Active"), default=True)

    class Meta:
        verbose_name = _("Municipality")
        verbose_name_plural = _("Municipalities")

    def __str__(self):
        return self.name


class Ward(TimeStampedModel, SoftDeletableModel):
    municipality = models.ForeignKey(
        Municipality,
        on_delete=models.CASCADE,
        related_name="wards",
        verbose_name=_("Municipality"),
    )
    name = models.CharField(_("Name"), max_length=255)
    code = models.CharField(_("Code"), max_length=50)
    ward_number = models.IntegerField(_("Ward Number"))
    population = models.IntegerField(_("Population"), null=True, blank=True)
    area_km2 = models.FloatField(_("Area (km²)"), null=True, blank=True)
    boundary = models.GeometryField(_("Boundary"), srid=4326, null=True, blank=True)
    councillor_name = models.CharField(_("Councillor Name"), max_length=255, blank=True)
    councillor_contact = models.CharField(_("Councillor Contact"), max_length=255, blank=True)

    class Meta:
        verbose_name = _("Ward")
        verbose_name_plural = _("Wards")
        unique_together = ("municipality", "code")

    def __str__(self):
        return f"{self.municipality.name} - {self.name}"
