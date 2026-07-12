from rest_framework import serializers

from apps.core.models.time_stamp import TimeStampModel


class TimeStampSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    class Meta:
        model = TimeStampModel
        fields = ('created_at', 'updated_at')
