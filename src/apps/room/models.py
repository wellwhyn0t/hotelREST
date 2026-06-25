from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone
from django.utils.timezone import timedelta
from django.utils.translation import gettext_lazy as _


class RoomQuerySet(models.QuerySet):
    pass


class RoomManager(models.Manager):
    def get_queryset(self):
        return RoomQuerySet(self.model, using=self._db)

    def free_for_date(self, check_in, check_out):
        """
        Свободна ли комнта в даты
        """

        return self.exclude(
            booking__check_in__lt=check_out,
            booking__check_out__gt=check_in,
        )

    def free_for_type(self, room_type, check_in, check_out):
        """
        Свободна ли комната определенного типа в даты
        """
        rooms = self.free_for_date(check_in=check_in, check_out=check_out)
        rooms = rooms.filter(room_type=room_type).order_by(
            'floor',
            'number',
        )
        return rooms


class RoomTypeQuerySet(models.QuerySet):
    pass


class RoomTypeManager(models.Manager):
    def get_queryset(self):
        return RoomTypeQuerySet(self.model, using=self._db)


class RoomType(models.Model):
    objects = RoomTypeManager()
    name = models.CharField(_('Название типа комнаты'), max_length=50)
    cost = models.DecimalField(
        _('Цена для типа комнаты'),
        max_digits=20,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(Decimal('0.00'))],
    )
    capacity = models.PositiveIntegerField(_('Вместительность'), default=0)
    description = models.TextField(_('Описание типа'), blank=True, max_length=200)

    class Meta:
        db_table = 'room_type'
        verbose_name = _('Тип комнаты')
        verbose_name_plural = _('Типы комнат')

    def clean(self):
        super().clean()

    def __str__(self):
        return f'{self.name} {self.cost}'


class Room(models.Model):
    objects: RoomManager = RoomManager()
    id = models.AutoField(primary_key=True)
    room_type = models.ForeignKey(
        RoomType,
        on_delete=models.CASCADE,
        verbose_name=_('Тип комнаты'),
        related_name='room',
    )
    number = models.PositiveIntegerField(_('Номер'), unique=True)
    floor = models.PositiveIntegerField(_('Этаж'))

    class Meta:
        db_table = 'room'
        verbose_name = _('Комната')
        verbose_name_plural = _('Комнаты')

    def _active_booking(self, date=None):
        date = date or timezone.now().date()
        return self.booking_set.filter(
            check_in__lte=date,
            check_out__gte=date,
        ).first()

    @property
    def is_free_today(self):
        return self._active_booking() is None

    @property
    def date_free(self):
        if not self.is_free_today:
            date = self._active_booking().check_out + timedelta(days=1)
            date = _(f'с {date}')  ###!!!почитать как переделать перевод
            return date
        return 'свободна'

    @property
    def dates_booked(self):
        if self.is_free_today:
            return ''
        booking = self._active_booking()
        return {
            'check_in': booking.check_in,
            'check_out': booking.check_out,
        }

    @property
    def date_check_in(self):
        if self.is_free_today:
            return ''
        booking = self._active_booking()
        return booking.check_in

    @property
    def date_check_out(self):
        if self.is_free_today:
            return ''
        booking = self._active_booking()
        return booking.check_out

    @property
    def today_user(self):
        if self.is_free_today:
            return None
        booking = self._active_booking()
        if not booking:
            return None
        user = booking.user.full_name
        return user

    def clean(self):
        super().clean()

    def __str__(self):
        return f'э.{self.floor} к.{self.number} т.{self.room_type}'


"""
    Логично убрать room_ у проперти, доделать шаблоны(детеил в особенности)
"""
