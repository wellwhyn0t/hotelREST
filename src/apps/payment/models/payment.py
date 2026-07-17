from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models.time_stamp import TimeStampModel
from apps.payment.managers import PaymentQuerySet

# from apps.core.validators.payment import (
#     validate_payment_due_date,
# )


class Payment(TimeStampModel):
    """
    invoice\n
    method(def=online)
    """

    objects: PaymentQuerySet = PaymentQuerySet.as_manager()
    id = models.AutoField(primary_key=True)
    invoice = models.ForeignKey(
        'payment.Invoice',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name=_('Счёт'),
    )
    amount = models.DecimalField(
        _('Оплаченная сумма'),
        max_digits=20,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[
            MinValueValidator(
                Decimal('0.00'), message=_('Оплаченная сумма не может быть ниже 0')
            )
        ],
    )

    class PaymentMethod(models.TextChoices):
        CASH = 'Cash', _('Наличные')
        CARD = 'Card', _('Картой')
        ONLINE = 'Online', _('Онлайн')

    class PaymentStatus(models.TextChoices):
        CREATED = 'Created', _('Создан')
        PAID = 'Paid', _('Оплачен')
        CANCELED = 'Canceled', _('Отменен')

    status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.CREATED,
        verbose_name=_('Статус оплаты'),
    )
    method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.ONLINE,
        verbose_name=_('Метод оплаты'),
    )

    class Meta:
        verbose_name = _('Платёж')
        verbose_name_plural = _('Платежи')
        db_table = 'payment'

    def __str__(self):
        return f'{self.amount} платёж'
