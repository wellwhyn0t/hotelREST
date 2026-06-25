from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.booking.models import Booking

# from apps.core.validators.payment import (
#     validate_payment_due_date,
# )
from apps.maintenance.models import SelectedMaintenance


class Invoice(models.Model):
    """
    booking
    due_date
    """

    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        verbose_name=_('Бронирование'),
        related_name='invoice',
    )
    total_cost = models.DecimalField(
        _('Конечная стоимость'),
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(
                Decimal('0.00'),
                message=_('Конечная стоимость не может быть ниже 0'),
            )
        ],
    )
    created_at = models.DateTimeField(_('Время создания'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Время обновления'), auto_now=True)
    due_date = models.DateField(
        _('Дата оплаты'),
    )

    class Meta:
        db_table = 'invoice'
        verbose_name = _('Счёт оплаты')
        verbose_name_plural = _('Счета оплаты')

    def calculate_maintenance_cost(self):
        services = SelectedMaintenance.objects.filter(booking=self.booking)
        cost = sum(service.total_cost for service in services)
        return cost

    def calculate_nights_cost(self):
        booking = self.booking
        cost = booking.room.room_type.cost
        nights = (booking.check_out - booking.check_in).days
        nights_cost = nights * cost
        return nights_cost

    def calculate_total_cost(self):
        return self.calculate_nights_cost() + self.calculate_maintenance_cost()

    def save(self, *args, **kwargs):
        self.total_cost = self.calculate_total_cost()
        self.full_clean()
        super().save(*args, **kwargs)

    def clean(self):
        super().clean()
        # validate_payment_due_date(self.due_date)

    def __str__(self):
        return f'{self.booking} {self.total_cost}'


class PaymentQuerySet(models.QuerySet):
    def with_invoice(self):
        return self.select_related('invoice')

    def with_booking(self):
        return self.select_related('invoice__booking')

    def with_user(self):
        return self.select_related('invoice__booking__user')

    def with_room(self):
        return self.select_related(
            'invoice__booking__room',
            'invoice__booking__room__room_type',
        )

    def with_maintenance(self):
        return self.prefetch_related(
            'invoice__booking__maintenance',
        )

    def with_all(self):
        return self.select_related(
            'invoice',
            'invoice_bookin',
            'invoice_booking_user',
            'invoice__booking__room',
            'invoice__booking__room__room_type',
        )


class PaymentManager(models.Manager):
    def get_queryset(self):
        return PaymentQuerySet(self.model, using=self._db)


class Payment(models.Model):
    """
    invoice\n
    method(def=online)
    """

    objects: PaymentQuerySet = PaymentQuerySet.as_manager()
    id = models.AutoField(primary_key=True)
    invoice = models.ForeignKey(
        Invoice,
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
        CREATED = ('Создан',)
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
