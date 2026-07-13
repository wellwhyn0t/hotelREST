from rest_framework import viewsets

from apps.booking.api.serializers.booking_guest import BookingGuestSerializer
from apps.booking.models.booking_guest import BookingGuest


class BookingGuestViewSet(viewsets.ModelViewSet):
    queryset = BookingGuest.objects.all()
    serializer_class = BookingGuestSerializer
