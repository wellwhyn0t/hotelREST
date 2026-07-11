from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.abstract_model import TimeStampModel
from apps.maintenance.managers import MaintenanceManager


class Maintenance(TimeStampModel):
    objects: MaintenanceManager = MaintenanceManager
    name = models.CharField(
        _('Название услуги'),
        max_length=100,
        unique=True,
    )
    cost = models.DecimalField(
        _('Стоимость услуги'),
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(
                Decimal('0.01'),
                message=_('Стоимость не может быть отрицательной'),
            )
        ],
    )
    maintenance_category = models.ForeignKey(
        'maintenance.MaintenanceCategory',
        on_delete=models.PROTECT,
        verbose_name=_('Категория услуги'),
        related_name='maintenance',  # Исправлено: было 'maintenance_category' — конфликт имени с полем
    )

    class Meta:
        db_table = 'maintenance'
        verbose_name = _('Услуга')
        verbose_name_plural = _('Услуги')
        ordering = ['name']

    def __str__(self):
        return self.name
