from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.booking.managers import BookingRequestManager
from apps.core.models.abstract_model import TimeStampModel
from apps.core.validators import (
    validate_bookings_dates as validate_bookings_dates,
)


class BookingRequest(TimeStampModel):
    objects: BookingRequestManager = BookingRequestManager()

    class Status(models.TextChoices):
        NEW = 'new', _('Новая')
        IN_PROGRESS = 'in_progress', _('В обработке')
        APPROVED = 'approved', _('Одобрена')  # → создаётся Booking
        REJECTED = 'rejected', _('Отклонена')

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    guest = models.ForeignKey(
        'user.Guest',
        verbose_name=_('Гость'),
        related_name='booking_request',
        on_delete=models.CASCADE,
    )
    room_type = models.ForeignKey(
        'room.RoomType',
        on_delete=models.PROTECT,
        related_name='booking_request',
        null=True,
    )
    approved_booking = models.ForeignKey(
        'booking.Booking',
        verbose_name=_('Бронирование в случае утверждения'),
        related_name='booking_request',
        null=True,
        on_delete=models.PROTECT,
    )
    check_in = models.DateField(
        _('Дата въезда'),
    )
    check_out = models.DateField(
        _('Дата выезда'),
    )

    class Meta:
        verbose_name = _('Заявка бронирования')
        verbose_name_plural = _('Заявки бронирования')
        db_table = 'booking_request'

    def __str__(self):
        return f'ID>{self.guest} #{self.status}'
