from django.db import models
from django.utils.translation import gettext_lazy as _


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


class MaintenanceCategory(models.Model):
    objects: MaintenanceCategoryManager = MaintenanceCategoryManager()
    name = models.CharField(
        _('Название категории услуги'),
        max_length=100,
        unique=True,
    )
    description = models.TextField(_('Описание категории услуги'), max_length=200)

    class Meta:
        db_table = 'maintenance_category'
        verbose_name = _('Категория услуг')
        verbose_name_plural = _('Категории услуг')
        ordering = ['name']

    def __str__(self):
        return self.name
