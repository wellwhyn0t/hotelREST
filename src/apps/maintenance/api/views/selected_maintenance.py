from rest_framework import viewsets

from apps.maintenance.api.serializers.selected_maintenance import (
    SelectedMaintenanceSerializer,
)
from apps.maintenance.models.selected_maintenance import SelectedMaintenance


class SelectedMaintenanceViewSet(viewsets.ModelViewSet):
    queryset = SelectedMaintenance.objects.all()
    serializer_class = SelectedMaintenanceSerializer
