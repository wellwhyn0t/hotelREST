from rest_framework import viewsets

from apps.maintenance.api.serializers.maintenance import MaintenanceSerializer
from apps.maintenance.models.maintenance import Maintenance


class MaintenanceViewSet(viewsets.ModelViewSet):
    queryset = Maintenance.objects.all()
    serializer_class = MaintenanceSerializer
