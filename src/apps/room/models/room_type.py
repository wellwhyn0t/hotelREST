from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.abstract_model import TimeStampModel
from apps.room.managers import RoomTypeManager


class RoomType(TimeStampModel):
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
    objects = RoomTypeManager()

    class Meta:
        db_table = 'room_type'
        verbose_name = _('Тип комнаты')
        verbose_name_plural = _('Типы комнат')

    def __str__(self):
        return f'{self.name} {self.cost}'

    def clean(self):
        super().clean()
