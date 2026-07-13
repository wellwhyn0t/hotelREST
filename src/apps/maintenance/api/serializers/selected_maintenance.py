from rest_framework import serializers

from apps.maintenance.models.selected_maintenance import SelectedMaintenance


class SelectedMaintenanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = SelectedMaintenance
        fields = '__all__'
