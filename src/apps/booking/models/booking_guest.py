from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.abstract_model import TimeStampModel
from apps.core.validators import (
    validate_bookings_dates as validate_bookings_dates,
)


class BookingGuest(TimeStampModel):
    booking = models.ForeignKey(
        'booking.Booking',
        related_name='booking_guest',
        verbose_name=_('Бронирование'),
        on_delete=models.PROTECT,
    )
    guest = models.ForeignKey(
        'user.Guest',
        related_name='booking_guest',
        verbose_name=_('Гость'),
        on_delete=models.PROTECT,
    )

    class Meta:
        verbose_name = _('Бронирование и гость')
        verbose_name_plural = _('Бронирования и гости')
        db_table = 'booking_guest'

    def __str__(self):
        return f'ID>{self.guest} #{self.booking}'
