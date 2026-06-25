from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.validators import (
    validate_bookings_dates as validate_bookings_dates,
)
from apps.room.models import Room, RoomType
from apps.user.models import Guest


class BookingQuerySet(models.QuerySet):
    def with_user(self):
        return self.select_related('user')

    def with_room(self):
        return self.select_related('room')

    def with_room_and_type(self):
        return self.with_room().select_related(
            'room__room_type',
        )


class BookingManager(models.Manager):
    def get_queryset(self):
        return BookingQuerySet(self.model, using=self._db)


class BookingRequestQuerySet(models.QuerySet):
    pass


class BookingRequestManager(models.Manager):
    def get_queryset(self):
        return BookingRequestQuerySet(self.model, using=self._db)


class Booking(models.Model):
    objects: BookingManager = BookingManager()
    room = models.ForeignKey(Room, on_delete=models.PROTECT, related_name='booking')
    guest = models.ForeignKey(Guest, on_delete=models.PROTECT, related_name='booking')

    check_in = models.DateField(
        _('Дата въезда'),
    )
    check_out = models.DateField(
        _('Дата выезда'),
    )
    STATUS_CHOICES = (
        ('confirmed', _('Подтверждена')),
        ('canceled', _('Отменена')),
        ('completed', _('Завершена')),
    )
    created_at = models.DateTimeField(_('Время создания'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Время обновления'), auto_now=True)

    class Meta:
        verbose_name = _('Бронирование')
        verbose_name_plural = _('Бронирования')
        db_table = 'booking'

    def clean(self):
        super().clean()
        validate_bookings_dates(self.check_in, self.check_out)

    def __str__(self):
        return f'{self.pk} - {self.room}'


class BookingRequest(models.Model):
    objects: BookingManager = BookingRequestManager()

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
        Guest,
        verbose_name=_('Гость'),
        related_name='booking_request',
        on_delete=models.CASCADE,
    )
    room_type = models.ForeignKey(
        RoomType,
        on_delete=models.PROTECT,
        related_name='booking_request',
        null=True,
    )
    approved_booking = models.ForeignKey(
        Booking,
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


class BookingGuest(models.Model):
    booking = models.ForeignKey(
        Booking,
        related_name='booking_guest',
        verbose_name=_('Бронирование'),
        on_delete=models.PROTECT,
    )
    guest = models.ForeignKey(
        Guest,
        related_name='booking_guest',
        verbose_name=_('Гость'),
        on_delete=models.PROTECT,
    )

    class Meta:
        verbose_name = _('Бронирование и гость')
        verbose_name_plural = _('Бронирования и гости')
        db_table = 'booking_guest'
