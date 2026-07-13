from rest_framework import serializers

from apps.maintenance.models.maintenance import Maintenance


class MaintenanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Maintenance
        fields = '__all__'
