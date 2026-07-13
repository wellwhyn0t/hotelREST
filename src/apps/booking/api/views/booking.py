from rest_framework import viewsets

from apps.booking.api.serializers.booking import BookingSerializer
from apps.booking.models.booking import Booking


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
