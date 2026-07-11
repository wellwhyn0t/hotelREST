from django.db import models


class RoomQuerySet(models.QuerySet):
    pass


class RoomManager(models.Manager):
    def get_queryset(self):
        return RoomQuerySet(self.model, using=self._db)

    def free_for_date(self, check_in, check_out):
        """
        Свободна ли комнта в даты
        """

        return self.exclude(
            booking__check_in__lt=check_out,
            booking__check_out__gt=check_in,
        )

    def free_for_type(self, room_type, check_in, check_out):
        """
        Свободна ли комната определенного типа в даты
        """
        rooms = self.free_for_date(check_in=check_in, check_out=check_out)
        rooms = rooms.filter(room_type=room_type).order_by(
            'floor',
            'number',
        )
        return rooms


class RoomTypeQuerySet(models.QuerySet):
    pass


class RoomTypeManager(models.Manager):
    def get_queryset(self):
        return RoomTypeQuerySet(self.model, using=self._db)
