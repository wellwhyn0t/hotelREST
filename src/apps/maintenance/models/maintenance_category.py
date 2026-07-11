from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.abstract_model import TimeStampModel
from apps.maintenance.managers import MaintenanceCategoryManager


class MaintenanceCategory(TimeStampModel):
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
