from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.booking.models import Booking


class MaintenanceCategoryQuerySet(models.QuerySet):
    def with_maintenance_count(self):
        return self.annotate(maintenance_count=models.Count('maintenances'))


class MaintenanceCategoryManager(models.Manager):
    def get_queryset(self):
        return MaintenanceCategoryQuerySet(self.model, using=self._db)


class MaintenanceQuerySet(models.QuerySet):
    def with_category(self):
        return self.select_related('maintenance_category')

    def active(self):
        # Добавьте поле is_active, если нужна фильтрация
        return self.filter(is_active=True) if hasattr(self.model, 'is_active') else self


class MaintenanceManager(models.Manager):
    def get_queryset(self):
        return MaintenanceQuerySet(self.model, using=self._db)


class SelectedMaintenanceQuerySet(models.QuerySet):
    def with_related(self):
        return self.select_related('booking', 'maintenance__maintenance_category')

    def for_booking(self, booking_id):
        return self.filter(booking_id=booking_id)


class SelectedMaintenanceManager(models.Manager):
    def get_queryset(self):
        return SelectedMaintenanceQuerySet(self.model, using=self._db)


class MaintenanceCategory(models.Model):
    objects: MaintenanceCategoryManager = MaintenanceCategoryManager()
    name = models.CharField(
        _('Название категории услуги'),
        max_length=100,
        unique=True,
    )
    description = models.TextField(_('Описание категории услуги'), max_length=200)

    class Meta:
        db_table = 'maintenance_category'
        verbose_name = _('Категория услуг')
        verbose_name_plural = _('Категории услуг')
        ordering = ['name']

    def __str__(self):
        return self.name


class Maintenance(models.Model):
    objects: MaintenanceManager = MaintenanceManager
    name = models.CharField(
        _('Название услуги'),
        max_length=100,
        unique=True,
    )
    cost = models.DecimalField(
        _('Стоимость услуги'),
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(
                Decimal('0.01'),
                message=_('Стоимость не может быть отрицательной'),
            )
        ],
    )
    maintenance_category = models.ForeignKey(
        MaintenanceCategory,
        on_delete=models.PROTECT,
        verbose_name=_('Категория услуги'),
        related_name='maintenance',  # Исправлено: было 'maintenance_category' — конфликт имени с полем
    )

    class Meta:
        db_table = 'maintenance'
        verbose_name = _('Услуга')
        verbose_name_plural = _('Услуги')
        ordering = ['name']

    def __str__(self):
        return self.name


class SelectedMaintenance(models.Model):
    objects: SelectedMaintenanceManager = SelectedMaintenanceManager()

    booking = models.ForeignKey(
        Booking,
        on_delete=models.PROTECT,
        verbose_name=_('Бронирование'),
        related_name='selected_maintenances',  # Исправлено: было 'booking' — конфликт с именем модели
    )
    maintenance = models.ForeignKey(
        Maintenance,
        on_delete=models.PROTECT,
        verbose_name=_('Услуга'),
        related_name='selected_maintenances',  # Исправлено: было 'maintenance' — конфликт с именем модели
    )
    count = models.PositiveIntegerField(
        _('Количество'),
        default=1,
        validators=[
            MinValueValidator(
                1,
                message=_('Количество услуг минимум 1'),
            )
        ],
    )
    unit_price = models.DecimalField(
        _('Единичная стоимость'),
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(
                Decimal('0.00'),
                message=_('Стоимость за одну услугу не может быть ниже 0'),
            )
        ],
    )
    total_cost = models.DecimalField(
        _('Конечная стоимость'),
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(
                Decimal('0.00'),
                message=_('Стоимость за одну услугу не может быть ниже 0'),
            )
        ],
    )
    created_at = models.DateTimeField(_('Время создания'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Время обновления'), auto_now=True)

    class Meta:
        db_table = 'selected_maintenance'
        verbose_name = _('Выбранная услуга')
        verbose_name_plural = _('Выбранные услуги')
        ordering = ['-id']

    def clean(self):
        super().clean()
        if self.count < 1:
            raise models.ValidationError({'count': _('Количество услуг минимум 1')})

    def save(self, *args, **kwargs):
        """
        Сохраняем цену услуги на момент выбора клиентом.
        При создании берём актуальную цену из справочника.
        При обновлении пересчитываем итог по сохранённой unit_price.
        """
        if self._state.adding:
            # Объект создаётся — фиксируем цену из справочника
            self.unit_price = self.maintenance.cost

        self.total_cost = Decimal(str(self.count)) * self.unit_price

        super().save(*args, **kwargs)

        # Пересчёт счёта бронирования
        if hasattr(self.booking, 'invoice'):
            self.booking.invoice.save()

    def __str__(self):
        return f'{self.maintenance}: {self.total_cost}'
