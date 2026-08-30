from rest_framework import serializers

from .models import Notification


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            "id",
            "recipient",
            "title",
            "message",
            "type",
            "is_read",
            "read_at",
            "action_url",
            "related_object_id",
            "related_object_type",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "recipient",
            "created_at",
            "updated_at",
            "read_at",
        ]
