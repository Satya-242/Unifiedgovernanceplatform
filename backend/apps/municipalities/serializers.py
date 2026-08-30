from rest_framework import serializers

from .models import Municipality, Ward


class MunicipalitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Municipality
        fields = "__all__"
        read_only_fields = ("created_at", "updated_at", "is_deleted", "deleted_at")


class WardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ward
        fields = "__all__"
        read_only_fields = ("created_at", "updated_at", "is_deleted", "deleted_at")
