from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

# from apps.core.validators.payment import (
#     validate_payment_due_date,
# )
from apps.core.models.abstract_model import TimeStampModel
from apps.maintenance.models import SelectedMaintenance


class Invoice(TimeStampModel):
    """
    booking
    due_date
    """

    booking = models.ForeignKey(
        'booking.Booking',
        on_delete=models.CASCADE,
        verbose_name=_('Бронирование'),
        related_name='invoice',
    )
    total_cost = models.DecimalField(
        _('Конечная стоимость'),
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(
                Decimal('0.00'),
                message=_('Конечная стоимость не может быть ниже 0'),
            )
        ],
    )
    due_date = models.DateField(
        _('Дата оплаты'),
    )

    class Meta:
        db_table = 'invoice'
        verbose_name = _('Счёт оплаты')
        verbose_name_plural = _('Счета оплаты')

    def __str__(self):
        return f'{self.booking} {self.total_cost}'

    def save(self, *args, **kwargs):
        self.total_cost = self.calculate_total_cost()
        self.full_clean()
        super().save(*args, **kwargs)

    def clean(self):
        super().clean()
        # validate_payment_due_date(self.due_date)

    def calculate_maintenance_cost(self):
        services = SelectedMaintenance.objects.filter(booking=self.booking)
        cost = sum(service.total_cost for service in services)
        return cost

    def calculate_nights_cost(self):
        booking = self.booking
        cost = booking.room.room_type.cost
        nights = (booking.check_out - booking.check_in).days
        nights_cost = nights * cost
        return nights_cost

    def calculate_total_cost(self):
        return self.calculate_nights_cost() + self.calculate_maintenance_cost()
