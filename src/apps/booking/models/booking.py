from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.booking.managers import BookingQuerySet
from apps.core.models.time_stamp import TimeStampModel
from apps.core.validators import (
    validate_bookings_dates as validate_bookings_dates,
)


class Booking(TimeStampModel):
    objects: BookingQuerySet = BookingQuerySet.as_manager
    room = models.ForeignKey(
        'room.Room',
        on_delete=models.PROTECT,
        related_name='booking',
    )
    guest = models.ForeignKey(
        'user.Guest',
        on_delete=models.PROTECT,
        related_name='booking',
    )

    check_in = models.DateField(
        _('Дата въезда'),
    )
    check_out = models.DateField(
        _('Дата выезда'),
    )

    class StatusChoices(models.TextChoices):
        CONFIRMED = ('confirmed', _('Подтверждена'))
        CANCELED = ('canceled', _('Отменена'))
        COMPLETED = ('completed', _('Завершена'))

    status = models.CharField(
        _('Статус бронирования'),
        max_length=50,
        choices=StatusChoices,
        default=StatusChoices.CONFIRMED,
    )

    class Meta:
        verbose_name = _('Бронирование')
        verbose_name_plural = _('Бронирования')
        db_table = 'booking'

    def __str__(self):
        return f'{self.pk} - {self.room}'

    def clean(self):
        super().clean()
        validate_bookings_dates(self.check_in, self.check_out)

    def cancel(self):
        """
        Тупое закрытие бронирования
            booking.status -> CANCELED
        """
        self.status = self.StatusChoices.CANCELED
        self.save()
