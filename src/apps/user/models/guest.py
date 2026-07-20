from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.time_stamp import TimeStampModel
from apps.core.validators import validate_phone_format
from apps.user.querysets import GuestQuerySet


class Guest(TimeStampModel):
    """
    Модель гостя для бронирования
    """

    user = models.OneToOneField(
        'User',
        on_delete=models.CASCADE,
        related_name='guest',
        null=True,
        blank=True,
    )

    first_name = models.CharField(
        _('Имя'),
        max_length=100,
        blank=True,
        null=False,
        default='',
    )
    middle_name = models.CharField(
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
        null=True,
        blank=True,
        unique=True,
    )
    phone = models.CharField(
        _('Телефон'),
        max_length=20,
        null=False,
        validators=[validate_phone_format],
    )
    objects: GuestQuerySet = GuestQuerySet.as_manager()

    class Meta:
        verbose_name = _('Клиент')
        verbose_name_plural = _('Клиенты')
        db_table = 'guest'

    def __str__(self):
        return f'{self.first_name}{self.last_name} #{self.phone}'

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'
