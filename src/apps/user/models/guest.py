from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.abstract_model import TimeStampModel
from apps.core.validators import validate_phone_format
from apps.user.managers import GuestManager


class Guest(TimeStampModel):
    """
    Модель гостя для бронирования
    """

    objects: GuestManager = GuestManager()
    first_name = models.CharField(
        _('Имя'),
        max_length=100,
        blank=True,
        null=False,
        default='',
    )
    midle_name = models.CharField(
        _('Отчество'),
        max_length=100,
        blank=True,
        null=False,
        default='',
    )
    last_name = models.CharField(
        _('Фамилия'),
        max_length=100,
        blank=True,
        null=False,
        default='',
    )
    passport_info = models.CharField(
        _('Серия и номер паспорта'),
        max_length=20,
        null=False,
        default='',
        unique=True,
    )
    phone = models.CharField(
        _('Телефон'),
        max_length=20,
        null=False,
        validators=[validate_phone_format],
    )

    class Meta:
        verbose_name = _('Клиент')
        verbose_name_plural = _('Клиенты')
        db_table = 'guest'

    def __str__(self):
        return f'{self.first_name}{self.last_name} #{self.phone}'

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'
