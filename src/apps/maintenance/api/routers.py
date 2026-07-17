from apps.core.api.routers import AppsRouter
from apps.maintenance.api.views.maintenance import MaintenanceViewSet
from apps.maintenance.api.views.maintenance_category import MaintenanceCategoryViewSet
from apps.maintenance.api.views.selected_maintenance import SelectedMaintenanceViewSet

router = AppsRouter()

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
