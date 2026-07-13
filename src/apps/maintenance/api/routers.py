from rest_framework import routers

from apps.maintenance.api.views.maintenance import MaintenanceViewSet
from apps.maintenance.api.views.maintenance_category import MaintenanceCategoryViewSet
from apps.maintenance.api.views.selected_maintenance import SelectedMaintenanceViewSet

router = routers.SimpleRouter()
router.register(
    r'maintenance_category',
    MaintenanceCategoryViewSet,
    basename='maintenance_category',
)
router.register(
    r'selected_maintenance',
    SelectedMaintenanceViewSet,
    basename='selected_maintenance',
)
router.register(
    r'maintenance',
    MaintenanceViewSet,
    basename='maintenance',
)
