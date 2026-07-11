from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.abstract_model import TimeStampModel
from apps.user.managers import UserManager


class User(AbstractBaseUser, PermissionsMixin, TimeStampModel):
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
