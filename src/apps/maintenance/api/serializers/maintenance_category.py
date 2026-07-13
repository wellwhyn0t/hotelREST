from rest_framework import serializers

from apps.maintenance.models.maintenance_category import MaintenanceCategory


class MaintenanceCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MaintenanceCategory
        fields = '__all__'
