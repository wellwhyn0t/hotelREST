from rest_framework import viewsets

from apps.booking.api.serializers.booking_request import BookingRequestSerializer
from apps.booking.models.booking_request import BookingRequest


class BookingRequestViewSet(viewsets.ModelViewSet):
    queryset = BookingRequest.objects.all()
    serializer_class = BookingRequestSerializer
