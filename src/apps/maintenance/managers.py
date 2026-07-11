from django.db import models


class MaintenanceCategoryQuerySet(models.QuerySet):
    def with_maintenance_count(self):
        return self.annotate(maintenance_count=models.Count('maintenances'))


class MaintenanceCategoryManager(models.Manager):
    def get_queryset(self):
        return MaintenanceCategoryQuerySet(self.model, using=self._db)


class MaintenanceQuerySet(models.QuerySet):
    def with_category(self):
        return self.select_related('maintenance_category')

    def active(self):
        # Добавьте поле is_active, если нужна фильтрация
        return self.filter(is_active=True) if hasattr(self.model, 'is_active') else self


class MaintenanceManager(models.Manager):
    def get_queryset(self):
        return MaintenanceQuerySet(self.model, using=self._db)


class SelectedMaintenanceQuerySet(models.QuerySet):
    def with_related(self):
        return self.select_related('booking', 'maintenance__maintenance_category')

    def for_booking(self, booking_id):
        return self.filter(booking_id=booking_id)


class SelectedMaintenanceManager(models.Manager):
    def get_queryset(self):
        return SelectedMaintenanceQuerySet(self.model, using=self._db)
