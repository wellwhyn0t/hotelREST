from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.validators import validate_phone_format
from apps.user.managers import GuestManager, UserManager


class Guest(models.Model):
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
    created_at = models.DateTimeField(_('Время создания'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Время обновления'), auto_now=True)

    class Meta:
        verbose_name = _('Клиент')
        verbose_name_plural = _('Клиенты')
        db_table = 'guest'

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'


class User(AbstractBaseUser, PermissionsMixin):
    """Модель пользователя"""

    objects: UserManager = UserManager()

    email = models.EmailField(_('Электронная почта'), max_length=254, unique=True)

    class UserType(models.TextChoices):
        ADMIN = ('admin', _('Администратор'))
        STAFF = ('staff', _('Персонал'))
        GUEST = ('guest', _('Гость'))

    user_type = models.CharField(
        _('Тип пользователя'),
        max_length=20,
        choices=UserType.choices,
        default=UserType.GUEST,
    )
    is_active = models.BooleanField(_('Статус активности'), default=True)
    created_at = models.DateTimeField(_('Время создания'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Время обновления'), auto_now=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = _('Аккаунт')
        verbose_name_plural = _('Аккаунты')
        db_table = 'user'

    def __str__(self):
        return self.email

    @property
    def is_staff(self):
        # Возвращает True, если пользователь админ или стафф
        return self.user_type in (self.UserType.STAFF, self.UserType.ADMIN)

    @property
    def is_admin(self):
        return self.user_type == self.UserType.ADMIN
