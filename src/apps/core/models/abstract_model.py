from django.db import models
from django.utils.translation import gettext_lazy as _


class TimeStampModel(models.Model):
    created_at = models.DateTimeField(
        _('Дата-время создания'), auto_now=False, auto_now_add=True
    )
    updated_at = models.DateTimeField(
        _('Дата-время обновления'), auto_now=True, auto_now_add=False
    )

    class Meta:
        abstract = True
