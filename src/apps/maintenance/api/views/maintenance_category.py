from rest_framework import viewsets

from apps.maintenance.api.serializers.maintenance_category import (
    MaintenanceCategorySerializer,
)
from apps.maintenance.models.maintenance_category import MaintenanceCategory


class MaintenanceCategoryViewSet(viewsets.ModelViewSet):
    queryset = MaintenanceCategory.objects.all()
    serializer_class = MaintenanceCategorySerializer
