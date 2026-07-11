from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.abstract_model import TimeStampModel
from apps.maintenance.managers import SelectedMaintenanceManager


class SelectedMaintenance(TimeStampModel):
    objects: SelectedMaintenanceManager = SelectedMaintenanceManager()

    booking = models.ForeignKey(
        'booking.Booking',
        on_delete=models.PROTECT,
        verbose_name=_('Бронирование'),
        related_name='selected_maintenances',  # Исправлено: было 'booking' — конфликт с именем модели
    )
    maintenance = models.ForeignKey(
        'maintenance.Maintenance',
        on_delete=models.PROTECT,
        verbose_name=_('Услуга'),
        related_name='selected_maintenances',  # Исправлено: было 'maintenance' — конфликт с именем модели
    )
    count = models.PositiveIntegerField(
        _('Количество'),
        default=1,
        validators=[
            MinValueValidator(
                1,
                message=_('Количество услуг минимум 1'),
            )
        ],
    )
    unit_price = models.DecimalField(
        _('Единичная стоимость'),
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(
                Decimal('0.00'),
                message=_('Стоимость за одну услугу не может быть ниже 0'),
            )
        ],
    )
    total_cost = models.DecimalField(
        _('Конечная стоимость'),
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(
                Decimal('0.00'),
                message=_('Стоимость за одну услугу не может быть ниже 0'),
            )
        ],
    )

    class Meta:
        db_table = 'selected_maintenance'
        verbose_name = _('Выбранная услуга')
        verbose_name_plural = _('Выбранные услуги')
        ordering = ['-id']

    def __str__(self):
        return f'{self.maintenance}: {self.total_cost}'

    def save(self, *args, **kwargs):
        """
        Сохраняем цену услуги на момент выбора клиентом.
        При создании берём актуальную цену из справочника.
        При обновлении пересчитываем итог по сохранённой unit_price.
        """
        if self._state.adding:
            # Объект создаётся — фиксируем цену из справочника
            self.unit_price = self.maintenance.cost

        self.total_cost = Decimal(str(self.count)) * self.unit_price

        super().save(*args, **kwargs)

        # Пересчёт счёта бронирования
        if hasattr(self.booking, 'invoice'):
            self.booking.invoice.save()

    def clean(self):
        super().clean()
        if self.count < 1:
            raise models.ValidationError({'count': _('Количество услуг минимум 1')})
