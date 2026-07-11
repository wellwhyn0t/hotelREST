from django.db import models


# from apps.core.validators.payment import (
#     validate_payment_due_date,
# )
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
