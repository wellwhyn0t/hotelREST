from django.db import models

from apps.core.validators import (
    validate_bookings_dates as validate_bookings_dates,
)


class BookingQuerySet(models.QuerySet):
    def with_user(self):
        return self.select_related('user')

    def with_room(self):
        return self.select_related('room')

    def with_room_and_type(self):
        return self.with_room().select_related(
            'room__room_type',
        )


class BookingManager(models.Manager):
    def get_queryset(self):
        return BookingQuerySet(self.model, using=self._db)


class BookingRequestQuerySet(models.QuerySet):
    pass


class BookingRequestManager(models.Manager):
    def get_queryset(self):
        return BookingRequestQuerySet(self.model, using=self._db)
